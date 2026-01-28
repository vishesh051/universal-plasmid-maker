# Universal Plasmid Maker

## Description
A bioinformatics tool to generate a universal plasmid for unknown organisms by:
- Detecting ORI from genome
- Applying design rules
- Integrating markers
- Removing restriction sites
- Building functional plasmid
- Validating with automated tests

## Inputs
- pUC19.fa
- Design_pUC19.txt
- markers.tab

## Outputs
- final_plasmid.fa
- test_results.txt

## Features
- ORI detection using AT-rich region method
- Design file parsing
- Marker handling
- Restriction site deletion (EcoRI test case)
- Automated plasmid construction
- Test validation system

## How to Run
```bash
python plasmid_builder.py
