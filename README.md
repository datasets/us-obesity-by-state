A third of American adults had obesity in 2025: 33.5%, up from 27.4% in 2011. In 2011 no state had an adult obesity rate of 35% or more; in 2025 at least 21 did, and three states reported no figure that year. This dataset gives the share of adults with obesity in every state, DC and the territories, for all adults and for men and women, each year since 2011, from the CDC's Behavioral Risk Factor Surveillance System.

## What stands out

- **West Virginia's 41.4% in 2024 is the highest of any state since 2011.** Of the states that reported in 2025, Alabama was highest, at 39.7%.
- **The lowest rates are in DC (24.2%), Colorado (25.7%) and Hawaii (26.4%)** in 2025; in 2011 Colorado's rate was 20.7%.
- **Women now have higher rates than men**: 34.3% against 32.7% in 2025; in 2011 men's rate was slightly higher (27.8% against 27.1%).

## Data

- `data/us-obesity-by-state.csv`: one row per year, place and sex from 2011: the share of adults aged 18 and over with obesity, with its 95% confidence interval and the number of people surveyed. Places are the 50 states, DC, Guam, Puerto Rico, the US Virgin Islands and the United States as a whole.

Obesity here means a body mass index of 30 or more, worked out from the height and weight people report in a telephone survey; people tend to under-report weight, so measured rates are higher. CDC changed the survey's weighting method in 2011, so these figures do not join up with earlier years. Some places have no estimate in some years because too few people were surveyed or no data were reported. California, Mississippi, Nevada and the US Virgin Islands have no figure for 2025, so that year's national rate leaves those three states out. California's rate is well below average, so the national figure is probably a little high, and the rise from 33.1% in 2024 may not be real.

## Source and licence

Centers for Disease Control and Prevention, Division of Nutrition, Physical Activity, and Obesity: [Nutrition, Physical Activity, and Obesity - Behavioral Risk Factor Surveillance System](https://data.cdc.gov/Nutrition-Physical-Activity-and-Obesity/Nutrition-Physical-Activity-and-Obesity-Behavioral/hn4x-zwk7), question "Percent of adults aged 18 years and older who have obesity". The dataset is marked Public Domain on data.cdc.gov.

## Upkeep

Updated annually. CDC adds each year's survey results in the autumn of the following year; a GitHub Actions job checks monthly, rebuilds the file with `python3 scripts/build.py` (standard library only), runs a data check (no empty, shrunken or reshaped file, no lost rows) and commits to the main branch if it passes. The figures quoted above are for 2025.
