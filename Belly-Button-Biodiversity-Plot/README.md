# Belly Button Biodiversity Plot

 https://abdoul84.github.io/Plot.ly-Homework/
 
![Bacteria by filterforge.com](Images/bacteria.jpg)

Built an interactive dashboard to explore the [Belly Button Biodiversity dataset](http://robdunnlab.com/projects/belly-button-biodiversity/), which catalogs the microbes that colonize human navels.

The dataset reveals that a small handful of microbial species (also called operational taxonomic units, or OTUs, in the study) were present in more than 70% of people, while the rest were relatively rare.

## Step 1: Plotly

1. Used the D3 library to read in `samples.json`.

2. Created a horizontal bar chart with a dropdown menu to display the top 10 OTUs found in that individual.

* Used `sample_values` as the values for the bar chart.

* Used `otu_ids` as the labels for the bar chart.

* Used `otu_labels` as the hovertext for the chart.

  ![bar Chart](Images/hw01.png)

3. Created a bubble chart that displays each sample.

* Used `otu_ids` for the x values.

* Used `sample_values` for the y values.

* Used `sample_values` for the marker size.

* Used `otu_ids` for the marker colors.

* Used `otu_labels` for the text values.

![Bubble Chart](Images/bubble_chart.png)

4. Displayed the sample metadata, i.e., an individual's demographic information.

5. Displayed each key-value pair from the metadata JSON object somewhere on the page.

![hw](Images/hw03.png)

6.  All plots updates any time that a new sample is selected.

![hw](Images/hw02.png)

## Deployment

* Deployed my app using GitHub Pages.


## References

Hulcr, J. et al.(2012) _A Jungle in There: Bacteria in Belly Buttons are Highly Diverse, but Predictable_. Retrieved from: [http://robdunnlab.com/projects/belly-button-biodiversity/results-and-data/](http://robdunnlab.com/projects/belly-button-biodiversity/results-and-data/)

- - -

© 2021 Trilogy Education Services, LLC, a 2U, Inc. brand. Confidential and Proprietary. All Rights Reserved.

---

## Senegalese Soccer Stars (New Project)

Path: `senegal/`

- Static site with Tailwind, Chart.js, Plotly
- Fetches `senegal_player_stats.json` from S3 if `S3_JSON_URL` is set; falls back to local JSON
- Local preview: `cd senegal && python3 -m http.server 8080` -> open `http://localhost:8080`

### Configure remote JSON
Add a small `<script>` tag near the top of `senegal/index.html` (before the data load) or inject via hosting platform:

```html
<script>
  window.S3_JSON_URL = 'https://your-bucket.s3.amazonaws.com/senegal_player_stats.json';
</script>
```

### Automated updates
- Recommended: GitHub Actions scheduled workflow at 08:00 and 20:00 UTC runs ETL and uploads JSON to S3
- Alternative: AWS Lambda + EventBridge with cron `0 8,20 * * ? *`
