# Li Zhang Lab website

The website of the Li Zhang Lab at the University of California, San Francisco (UCSF).

- Live site: https://mlizhangx.github.io/li-zhang-lab-website/
- Repository: `mlizhangx/li-zhang-lab-website`
- How to edit and maintain the site: see [MANUAL.md](MANUAL.md)

## About the lab

The lab is led by Dr. Li Zhang, Professor in the UCSF Department of Medicine and the Department of Epidemiology & Biostatistics, and an associate member of the UCSF Helen Diller Family Comprehensive Cancer Center. The lab builds statistical, computational and AI methods for cancer research. Its research areas are:

- **Immunoinformatics**: computational methods for T-cell and B-cell receptor repertoire sequencing, to understand how patients respond to cancer immunotherapy.
- **Cancer Epidemiology**: statistical methods to study cancer risk, outcomes and access to care across populations.
- **Clinical Trial Design**: design and analysis of cancer clinical trials.
- **LLMs for Clinical Data**: large language model pipelines that extract clinical variables from free-text pathology reports, with multi-agent checks and an audit trail.

## What is on the site

The site has five sections, in navigation order:

| Section | Content |
|---|---|
| **Home** | Animated network banner with a rotating headline, About the lab, Research Areas, a preview of Software & Tools with a numbers strip, a preview of the team, and the latest news |
| **Team Members** | The principal investigator, lab members grouped by role (for example postdoctoral fellows, research staff, graduate students), and alumni |
| **Software & Tools** | The lab's software packages. Each package has an introduction page with an overview, key features, installation steps, a workflow diagram, citation and related publications, plus links to its web interface, GitHub and documentation |
| **Publications** | Peer-reviewed papers grouped by year, with search, a publication-year range filter, a category list on the left (categories are set per paper in Pages CMS or in the import spreadsheet), and links to PubMed, DOI and PDF |
| **News & Events** | A photo carousel of lab events and a table of lab news and awards |

## How it is built

- A single static page (`index.html`) hosted on GitHub Pages. There is no server or database.
- All content lives in JSON files under `data/`. The page reads them when it loads and builds each section from them.
- Content is edited through Pages CMS, a web-based admin that saves changes as commits to this repository. Only repository collaborators can edit.
- Bulk publication imports from CSV or Excel run as a GitHub Actions workflow.
- Design: UCSF brand colours (Navy `#052049`, Teal `#16A0AC` and `#0E5258`, CTA Blue `#006BE9`), Syne for headings and Lato for body text. The layout works on desktop and mobile, and motion is turned off for visitors who prefer reduced motion.

## Repository layout

```
index.html              The site: layout, styles and motion
data/site.json          Home page text, research areas, numbers strip, page titles, footer contact
data/team.json          Principal investigator, member groups, alumni
data/products.json      Software & Tools packages and their introduction pages
data/publications.json  Publications
data/news.json          Events (carousel) and news (table)
media/                  Uploaded images and PDFs
imports/                Publication spreadsheets waiting to be imported
scripts/                Publication import script and spreadsheet template
.github/workflows/      Publication import workflow
.pages.yml              Pages CMS admin configuration
.nojekyll               Tells GitHub Pages to publish files as they are
README.md               This file
MANUAL.md               Editing and maintenance manual
```

## Contact

Li Zhang Lab, 550 16th Street, San Francisco, CA 94158 · li.zhang@ucsf.edu
