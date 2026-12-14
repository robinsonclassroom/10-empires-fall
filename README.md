# 10 Empires Fall (Siege Science: When Great Powers Fall)

Grade 9 World History and World Geography exploration: 10 empire falls, STEAM builds, and a Harry Potter themed STEAM night station.

## Students start here

**https://robinsonclassroom.github.io/10-empires-fall/**

Pick one fall and follow steps 1 to 7. The STEAM Night button at the top opens the five wizarding stations. The page has buttons to make your own copy of each Google Doc.

No computer? Use the [student packet](printables/Siege%20Science%20Student%20Packet.docx) and [Want More sheets](printables/Siege%20Science%20Want%20More%20Sheets.docx).

## For the teacher

Open `index.html` in a browser to use the student page.

## Rebuild

    pip install -r requirements.txt
    playwright install chromium
    python build_page.py   # student page (index.html)
    python render.py       # diagram images in dia/
    python build_docs.py   # student packet, teacher guide, Want More sheets
    python wizard.py       # STEAM night station pack
    python sheets2.py      # 50 Question, Activity and Want More sheets (v2/)

| File | What it holds |
|---|---|
| `content.py` | The 10 falls, sources, rubrics, supplies |
| `sheets.py` | Readings and questions |
| `builds.py` | 10 main builds and 30 Want More activities |
| `diagrams.py` | Labeled diagrams |
| `reading.py` | Videos, questions, Google Doc copy links |
| `more_long.py` | Dig deeper paragraphs with source numbers |
| `stations.py` | Five wizarding STEAM Night stations |
| `sheets2.py` | Google Doc sheets matched to the page steps |
| `sims.js` | 40 practice simulators (made-up numbers) |
| `maps.py`, `maps/` | One map per fall |
| `page_tpl.html` | Student page design and behavior |

`gdocs.py` and `bdocs.py` made an earlier set of sheets and are replaced by `sheets2.py`.

Map borders come from [aourednik/historical-basemaps](https://github.com/aourednik/historical-basemaps) (GPL-3.0). Coastlines and rivers come from [Natural Earth](https://www.naturalearthdata.com/).

The build designs have not been physically tested. Source links are listed in `content.py`.
