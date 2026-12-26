# One eel, four dams, five nights

![A map of the Susquehanna River beside a chart of one eel's journey down it](one-eel.svg)

In September 2023 people from the U.S. Fish and Wildlife Service caught an eel in Conodoguinet Creek, Pennsylvania, and gave her a transmitter. In November she left for the sea. This is her journey, drawn from the rows about her in their report.

The map and the chart share one north-south axis, so a dam on the map is at the same height as its line on the chart. Read down for distance and across for time.

## What is measured and what is not

- The nine receiver positions in the river, and her first and last times at each one, are from the report (Appendices A and C, transmitter A69-1604-14707). So are her length, her weight and the counts of 153 and 63. Times are Eastern Standard Time.
- Her line on the river map follows the middle of the channel. Nobody recorded her exact path.
- The thick line above Holtwood runs from the first time she was heard there to the last. There are gaps in the middle of that day when no receiver heard her.
- Her height on the chart is latitude, not miles swum, so a steeper line is only roughly a faster eel.
- That she went through a turbine at Conowingo is the report's conclusion for every eel in the study, because the dam was not spilling when they passed.
- For the canal and the Delaware River the report gives dates but not which receiver heard her, so those two rings are approximate. The dotted route from the bay to New Jersey is a guess.
- Nights run from sunset to sunrise, calculated for a point near Safe Harbor.
- The eel is drawn from general knowledge of silver eels. It is not a portrait.

## Sources

- Eyler and others, *Evaluation of Downstream Migration of Silver American Eel in the Susquehanna River Basin*, U.S. Fish and Wildlife Service, Sept 17, 2025: https://www.srbc.gov/srafrc/docs/2025/usfws-downstream-eel-study-2025.pdf
- Water shapes: U.S. Census Bureau TIGERweb. River centre lines: USGS NLDI. Coast: Natural Earth.
- Dam positions: © OpenStreetMap contributors, https://www.openstreetmap.org/copyright

## Drawing it again

`get.py` downloads the Census shapes. The other files the script reads are:

- `um.json`, `dm.json`: NLDI flowlines from gauge USGS-01578310, 140 km up the main stem (`UM`) and 40 km down (`DM`)
- `cono_um.json`, `cono_dm.json`: the same from gauge USGS-01570000, 80 km up and 30 km down
- `land.json`: Natural Earth `ne_10m_land.geojson`

The flowline addresses look like `https://api.water.usgs.gov/nldi/linked-data/nwissite/USGS-01578310/navigation/UM/flowlines?distance=140`. Then run `draw.py`, which also reads `labels.py`. It needs numpy and shapely.
