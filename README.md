Humanitarian Data Portfolio — Eddy Murphy Itse
Lead Systems Architect & Data Scientist building predictive data systems for
climate, crisis and resilience work, remotely worldwide.
Featured project: Sudan Displacement & Market Vulnerability
sudan-gap-analysis/ — an integrated response gap
analysis for Sudan, built in Power BI from IOM DTM displacement figures, ACLED
conflict events, and WFP staple food prices (via HDX), compared against
partner presence by state.
9.58 million IDPs and 2,938 conflict events across the states analysed
Displacement concentrated in Darfur (South Darfur 1.84M IDPs, North Darfur 1.76M)
Highest staple prices where conflict and displacement overlap
  (North Darfur 1,126 SDG, South Darfur 1,055 SDG)
Partner presence does not scale evenly with displacement, surfacing
  coverage gaps for prioritisation
Full write-up, method, findings and limitations:
sudan-gap-analysis/README.md ·
Dashboard PDF: sudan-response-gap-analysis.pdf
Featured demo: Multi-Sectoral Priority Index
priority_index_demo.ipynb / priority_index.py demonstrate the method
behind integrating multi-source operational signals into a decision-ready
priority score:
Signal
Stands in for
Weight
Conflict events (90 days)
ACLED-type event data
35%
Displaced share of population
IOM-DTM-type displacement flows
25%
Market price change
WFP-VAM-type market monitoring
20%
Service-coverage gap
Service / accessibility mapping
20%
Each signal is min-max normalised (0–1, higher = greater need), combined
into a weighted score, and districts are ranked into Monitor / Elevated /
Priority bands for automated gap analysis.
All data in the demo is synthetic, generated in the code itself.
No operational, employer or beneficiary data is included.
Run it
pip install -r requirements.txt
python priority_index.py
Sample output (synthetic): District G ranks first (score 0.864, Priority
band) on high conflict, displacement, market stress and service gap combined.
Wider work
PIMSI — Predictive Infrastructure for Humanitarian Strain: relational
  Power BI/DAX models automating a Resource Burden Index, reducing manual
  analytical latency by 35%.
Geospatial risk modelling and hazard mapping (QGIS, Python/GeoPandas).
MEAL data systems (KoboToolbox, MEAL DPro), early warning and
  anticipatory action analytics.
Stack
Python (pandas, GeoPandas) · SQL · QGIS · Power BI (DAX) · KoboToolbox · MCDA
Credentials
HND Computer Science · MITx MicroMasters in Data, Economics and Design of
Policy (in progress) · MEAL DPro · CALP CVA · UNSSC Youth, Peace and Security
Open to remote consultancies and roles worldwide, with travel as
assignments require.
