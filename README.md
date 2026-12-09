# BMW Sales Data Dashboard

**Wendy Xu | UW–Madison CS 320 | Fall 2026**

A Flask-based data exploration website for BMW vehicle sales records, combining data visualization, JSON endpoints and a simple A/B testing demonstration.

## Dataset

1,000 records and 11 variables, including model, year, region, fuel type, mileage, price and sales volume.

Source: [BMW Car Sales Classification Dataset](https://www.kaggle.com/datasets/junaid512/bmw-car-sales-classification-dataset).

## Features

- Interactive HTML data browsing and JSON data endpoint
- Dynamic price histograms with configurable bin counts
- Bar chart of the top ten BMW models by total recorded sales volume
- Donation-link A/B test: alternating variants for the first ten homepage visits, followed by selection based on accumulated clicks
- Email-format validation and local subscriber storage
- Per-IP JSON rate limiting with HTTP 429 and Retry-After headers

## Visualizations

### Price distribution
![Price distribution](dashboard1.svg)

### Detailed price distribution
![Detailed price distribution](dashboard1-query.svg)

### Top models by sales volume
![Top models](dashboard2.svg)

## Local setup

```bash
pip install -r requirements.txt
flask --app main run --host 127.0.0.1
```

Open http://127.0.0.1:5000/ in a browser. Run commands from the repository root.

## Scope and limitations

This is an educational prototype, not a production service. The A/B demonstration uses raw click counts rather than a statistically validated conversion-rate comparison. State is stored in memory, and the email and visitor endpoints are not designed for public deployment. Use fictional email addresses for testing. Do not expose the development server publicly.

This private repository contains coursework; confirm course and dataset sharing permissions before distribution.
