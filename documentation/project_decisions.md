# Project decisions and evidence rules

1. The academic capstone is a data-analysis study, not a website build.
2. The MediConnect business vision remains the motivation and potential application of the findings.
3. The four core tools are MySQL/SQL, Excel, Python and Tableau.
4. No hospital-bed analysis is included.
5. Specialist availability is not the same as facility presence or practitioner registration.
6. Do not infer a practitioner's county from a facility's county unless a reliable link is explicitly available.
7. Do not claim real-time appointment availability from static public datasets.
8. Preserve original raw files; cleaned copies go in `data/cleaned/`.
9. Every result must be traceable to a source and reference year.
10. If a dataset lacks a required field, document the limitation instead of inventing a value.
