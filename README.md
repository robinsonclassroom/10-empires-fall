# 10 Empires Fall (Siege Science: When Great Powers Fall)

Grade 9 World History and World Geography exploration: 10 empire falls, STEAM builds, and a Harry Potter themed STEAM night station.

Open `index.html` in a browser to use the student page.

## Rebuild

    pip install -r requirements.txt
    playwright install chromium
    python build_page.py   # student page (index.html)
    python render.py       # diagram images in dia/
    python build_docs.py   # student packet, teacher guide, Want More sheets
    python wizard.py       # STEAM night station pack
    python gdocs.py        # 10 question sheets (gdocs/)
    python bdocs.py        # 40 activity sheets (bdocs/)

| File | What it holds |
|---|---|
| `content.py` | The 10 falls, sources, rubrics, supplies |
| `sheets.py` | Readings and questions |
| `builds.py` | 10 main builds and 30 Want More activities |
| `diagrams.py` | Labeled diagrams |
| `reading.py` | Deeper reading, videos, questions, Google Doc copy links |
| `sims.js` | 40 practice simulators (made-up numbers) |
| `maps.py`, `maps/` | One map per fall |
| `page_tpl.html` | Student page design and behavior |

The Google question sheets also have a Notes and warm-ups section that was added in Google Docs, so `gdocs.py` does not produce it.

Map borders come from [aourednik/historical-basemaps](https://github.com/aourednik/historical-basemaps) (GPL-3.0). Coastlines and rivers come from [Natural Earth](https://www.naturalearthdata.com/).

The build designs have not been physically tested. Source links are listed in `content.py`.
