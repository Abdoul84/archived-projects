import os
import json
import time
import logging
from typing import List, Dict

import requests
import boto3
from botocore.exceptions import ClientError


logging.basicConfig(level=logging.INFO, format='[%(levelname)s] %(message)s')


FOOTBALL_DATA_API_KEY = os.getenv('FOOTBALL_DATA_API_KEY', '')
S3_BUCKET_NAME = os.getenv('S3_BUCKET_NAME', '')
S3_OBJECT_KEY = os.getenv('S3_OBJECT_KEY', 'senegal_player_stats.json')
AWS_REGION = os.getenv('AWS_DEFAULT_REGION', 'us-east-1')

# Leagues to scan (Premier League, Ligue 1, Serie A, Bundesliga, La Liga, Saudi Pro League)
LEAGUES = ['PL', 'FL1', 'SA', 'BL1', 'PD', 'SAU']


def fetch_league_scorers(league_code: str) -> Dict:
    url = f'https://api.football-data.org/v4/competitions/{league_code}/scorers'
    headers = {'X-Auth-Token': FOOTBALL_DATA_API_KEY}
    resp = requests.get(url, headers=headers, timeout=20)
    resp.raise_for_status()
    return resp.json()


def is_senegalese(player: Dict) -> bool:
    nationality = (player.get('nationality') or '').strip().lower()
    return nationality in {'senegal', 'sn', 'senegalese'}


def clean_players(raw_payloads: List[Dict]) -> List[Dict]:
    players: Dict[str, Dict] = {}
    for payload in raw_payloads:
        for entry in payload.get('scorers', []):
            player = entry.get('player', {})
            team = entry.get('team', {})
            if not player:
                continue
            if not is_senegalese(player):
                continue
            name = player.get('name') or 'Unknown'
            goals = int(entry.get('numberOfGoals') or 0)
            # Some endpoints may not return assists; default to 0
            assists = int((player.get('assists') or 0)) if isinstance(player.get('assists'), int) else 0
            matches = int((player.get('appearances') or 0)) if isinstance(player.get('appearances'), int) else 0
            club = team.get('name') or ''
            league = payload.get('competition', {}).get('code') or ''

            existing = players.get(name)
            if not existing:
                players[name] = {
                    'name': name,
                    'clubs': [c for c in [club] if c],
                    'leagues': [l for l in [league] if l],
                    'goals': goals,
                    'assists': assists,
                    'matches': matches,
                }
            else:
                # Merge unique clubs/leagues; take max of counters to avoid double-count
                if club and club not in existing['clubs']:
                    existing['clubs'].append(club)
                if league and league not in existing['leagues']:
                    existing['leagues'].append(league)
                existing['goals'] = max(existing['goals'], goals)
                existing['assists'] = max(existing['assists'], assists)
                existing['matches'] = max(existing['matches'], matches)

    # Sort by goals desc then assists desc
    cleaned = sorted(players.values(), key=lambda p: (-p['goals'], -p['assists'], p['name']))
    return cleaned


def upload_to_s3(data: List[Dict]) -> None:
    s3 = boto3.client('s3', region_name=AWS_REGION)
    body = json.dumps(data, ensure_ascii=False)
    try:
        s3.put_object(
            Bucket=S3_BUCKET_NAME,
            Key=S3_OBJECT_KEY,
            Body=body.encode('utf-8'),
            ContentType='application/json',
            CacheControl='no-cache, no-store, must-revalidate'
        )
        logging.info('Uploaded %d players to s3://%s/%s', len(data), S3_BUCKET_NAME, S3_OBJECT_KEY)
    except ClientError as e:
        logging.error('S3 upload failed: %s', e)
        raise


def main() -> None:
    if not FOOTBALL_DATA_API_KEY:
        raise RuntimeError('FOOTBALL_DATA_API_KEY is not set')
    if not S3_BUCKET_NAME:
        raise RuntimeError('S3_BUCKET_NAME is not set')

    logging.info('Starting ETL; scanning leagues: %s', ', '.join(LEAGUES))
    payloads: List[Dict] = []
    for i, league in enumerate(LEAGUES):
        try:
            payloads.append(fetch_league_scorers(league))
            # polite pause to stay well within free tier limits
            time.sleep(0.4)
        except Exception as e:
            logging.warning('Failed fetching league %s: %s', league, e)

    cleaned = clean_players(payloads)
    logging.info('Cleaned %d Senegalese players', len(cleaned))
    upload_to_s3(cleaned)
    logging.info('ETL completed')


if __name__ == '__main__':
    main()


