About 48,000 more people moved to Ireland than left it in the year to April 2026. In 1989 it was the other way round, with 44,000 more leaving than arriving. This dataset gives the number of people moving in and out each year since 1987, by where they came from or went to and by citizenship.

Updated annually, when the Central Statistics Office publishes its estimates in August. Each year runs to April. The figures for 2023 to 2026 are preliminary.

## What stands out

- **Ireland has swung between gaining and losing people.** More left than arrived in almost every year from 1987 to 1995, and again from 2010 to 2014. The biggest gain was in 2007, at 105,000. The biggest loss was in 1989.
- **Arrivals are falling but still high.** They went from 149,000 in 2024 to 111,000 in 2026. The last five years have all been above 100,000, which had only happened before in 2006 to 2008.
- **More Irish citizens leave than come back, though not by much.** About 35,000 left in the year to April 2026 and 30,000 returned. That has been the pattern since 2022. In 2012 the gap was far wider: 50,000 left and 20,000 returned. From 2017 to 2021 more came back than left.
- **Far fewer people now go to the UK.** It took 48,000 of the 71,000 who left in 1989. In 2026 it took 11,000 of 63,000, fewer than Australia's 12,000.

## Data

- `data/yearly.csv`: people arriving, people leaving and the difference, with men and women from 1992.
- `data/by_country.csv`: the same by country or group of countries people came from or went to.
- `data/by_citizenship.csv`: people arriving by citizenship from 1996, and leaving from 2006.

The last two files answer different questions. In 2026, 15,500 people came from the UK, but only 4,300 of all arrivals were British citizens.

## Caveats

- **These are estimates, not a count.** Ireland doesn't register people who leave. The Central Statistics Office works from its Labour Force Survey, adds people in shared accommodation from official records, and checks the result against visas and social security numbers. Small figures for one year can be well off.
- **It means people who move, or expect to move, for at least 12 months.** Short stays and holidays don't count.
- **Figures get revised.** Those for 2017 to 2022 changed after the 2022 census, and those since are preliminary. We don't know whether the years before 1996 were estimated in the same way.
- **The end of the year has moved.** Older editions say the year runs to mid-April. Since 2020 it has run to the end of April.
- **Up to 2005 the population was counted differently.** It meant everyone present on census night. Since then it has meant people who usually live in Ireland.
- **The country groups are broad.** Only the UK, the US, Canada and Australia have their own rows, and Canada and Australia only from 2008. The countries that joined the EU from 2004 are separate from 2005. Before that, all of these are in "Other countries".
- **We worked out the differences by country ourselves.** One published figure, for the US in 1989, doesn't match its own arrivals and departures. Others can differ from ours by 100 through rounding.

For the number of people living in Ireland, see [population of Ireland by county](https://datahub.io/core/ireland-population).

## Source and licence

Source: Central Statistics Office Ireland, Population and Migration Estimates, tables [PEA18](https://data.cso.ie/table/PEA18), [PEA23](https://data.cso.ie/table/PEA23) and [PEA24](https://data.cso.ie/table/PEA24), updated on 24 August 2026 and retrieved on 23 December 2026. The methods are in its [background notes](https://www.cso.ie/en/releasesandpublications/ep/p-pme/populationandmigrationestimatesapril2026/backgroundnotes/).

Licence: CC BY 4.0. The CSO's [copyright policy](https://www.cso.ie/en/aboutus/whoweare/copyrightpolicy/) says: "Statistical information on this website is accessible free of charge and licensed under Creative Commons Attribution (CC BY 4.0)." Please credit the CSO. DataHub joined the tables and worked out some of the differences.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/ireland-migration/blob/main/.github/workflows/update.yml) downloads the tables on the 9th of January, September and November. The build stops if a year is missing, the country groups change or the tables disagree on a total. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
