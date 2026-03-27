// Define the API endpoint
var queryUrl = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_week.geojson";

// Create the map
var myMap = L.map("map", {
  center: [37.09, -97.71],
  zoom: 5,
});

// Add a tile layer
var streetmap = L.tileLayer("https://api.mapbox.com/styles/v1/{id}/tiles/{z}/{x}/{y}?access_token={accessToken}", {
  attribution: "© <a href='https://www.mapbox.com/about/maps/'>Mapbox</a> © <a href='http://www.openstreetmap.org/copyright'>OpenStreetMap</a>",
  tileSize: 512,
  maxZoom: 18,
  zoomOffset: -1,
  id: "mapbox/streets-v11",
  accessToken: API_KEY
});

streetmap.addTo(myMap);

// Define functions for style, color, and radius
function mapStyle(feature) {
  return {
    opacity: 1,
    fillOpacity: 1,
    fillColor: mapColor(feature.properties.mag),
    color: "#000000",
    radius: mapRadius(feature.properties.mag),
    stroke: true,
    weight: 0.5
  };
}

function mapColor(mag) {
  const colors = ["#2c99ea", "#2ceabf", "#92ea2c", "#d5ea2c", "#eaa92c", "#ea2c2c"];
  return mag > 5 ? colors[5] :
         mag > 4 ? colors[4] :
         mag > 3 ? colors[3] :
         mag > 2 ? colors[2] :
         mag > 1 ? colors[1] :
                   colors[0];
}

function mapRadius(mag) {
  return mag === 0 ? 1 : mag * 4;
}

// Add Marker Clustering
var markers = L.markerClusterGroup();

// Fetch data and add filtered markers
function addMarkers(bounds) {
  d3.json(queryUrl).then(function(data) {
    var filteredData = data.features.filter(feature => {
      var lat = feature.geometry.coordinates[1];
      var lng = feature.geometry.coordinates[0];
      return bounds.contains([lat, lng]) && feature.properties.mag > 2.5;
    });

    L.geoJson(filteredData, {
      pointToLayer: function(feature, latlng) {
        return L.circleMarker(latlng);
      },
      style: mapStyle,
      onEachFeature: function(feature, layer) {
        layer.bindPopup("<strong>Magnitude:</strong> " + feature.properties.mag +
                        "<br><strong>Location:</strong> " + feature.properties.place);
      }
    }).addTo(markers);

    myMap.addLayer(markers);
  });
}

// Lazy load markers based on map bounds
myMap.on("moveend", function() {
  markers.clearLayers();
  addMarkers(myMap.getBounds());
});

// Initial load of markers
addMarkers(myMap.getBounds());

// Add a legend
var legend = L.control({ position: "bottomright" });

legend.onAdd = function() {
  var div = L.DomUtil.create("div", "info legend");
  var grades = [0, 1, 2, 3, 4, 5];
  var colors = ["#2c99ea", "#2ceabf", "#92ea2c", "#d5ea2c", "#eaa92c", "#ea2c2c"];

  for (var i = 0; i < grades.length; i++) {
    div.innerHTML +=
      "<i style='background: " + colors[i] + "'></i> " +
      grades[i] + (grades[i + 1] ? "&ndash;" + grades[i + 1] + "<br>" : "+");
  }
  return div;
};

legend.addTo(myMap);
