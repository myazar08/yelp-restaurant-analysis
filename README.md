# Yelp restaurant ratings

Open Yelp_Final_Project_Merve_Yazar.ipynb in JupyterLab. For a new installation use Python 3.13, run `python -m pip install -r requirements.txt`, then `python prepare.py` and `python -m jupyterlab`. Restart the kernel and run all cells. Plotly hover charts need a compatible JupyterLab renderer. The report contains static results.

## Main findings
Among 52,268 restaurant listings, average ratings rose from 3.30 stars in price group 1 to 3.58 in group 2. This difference held in all 13 US cities examined. The relationship between population and median reviews per restaurant was weak (Spearman rho = 0.052).

[Notebook](Yelp_Final_Project_Merve_Yazar.ipynb) | [Report](Final_Project_Ratings_on_Yelp_Merve_Yazar.pdf)

## Inputs
Download [Yelp JSON](https://business.yelp.com/data/resources/open-dataset/) to this folder as Yelp-JSON.zip before running prepare.py. It reads the business and check-in members from the nested archive and downloads [Census vintage 2021 population estimates](https://www2.census.gov/programs-surveys/popest/datasets/2020-2021/cities/totals/sub-est2021_all.csv). Alternatively put business.json, checkin.json and cities.csv in data/. Keep raw data out of Git. Follow Yelp's dataset agreement.

## Scope
The sample includes closed businesses. Review volume comes from business.review_count. Individual reviews were not analyzed. The Census extension covers 13 US cities with at least 600 listings. The selected tags can overlap. Notebook results describe this dataset only.

Codex helped prepare code, interpretations and checks.

