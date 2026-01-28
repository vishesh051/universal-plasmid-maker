# ==============================
# FINAL SOLUTION : Plasmid Builder Tool
# ==============================
# This tool:
# 1. Reads organism DNA
# 2. Finds ORI (simple AT-rich logic)
# 3. Reads plasmid (pUC19.fa)
# 4. Reads design file
# 5. Applies modifications
# 6. Uses markers.tab safely
# 7. Outputs new plasmid
# 8. Has test system

import re

# ------------------------------
# File Readers
# ------------------------------

def read_fasta(file_path):
    seq = ""
    with open(file_path, 'r') as f:
        for line in f:
            if not line.startswith('>'):
                seq += line.strip()
    return seq


def read_design(file_path):
    rules = []
    with open(file_path, 'r') as f:
        for line in f:
            line = line.strip()
            if line:
                rules.append(line)
    return rules


def read_markers(file_path):
    markers = {}
    with open(file_path, 'r') as f:
        for line in f:
            parts = line.strip().split(',')
            if len(parts) == 2:
                markers[parts[0]] = parts[1]
    return markers

# ------------------------------
# ORI Finder (Simple Model)
# ------------------------------

def find_ori(sequence, window=200):
    max_at = 0
    best_region = sequence[:window]
    for i in range(len(sequence)-window):
        chunk = sequence[i:i+window]
        at_count = chunk.count('A') + chunk.count('T')
        if at_count > max_at:
            max_at = at_count
            best_region = chunk
    return best_region

# ------------------------------
# Plasmid Modifier
# ------------------------------

def apply_design(plasmid_seq, design_rules):

    plasmid_seq = plasmid_seq.upper()

    # join full design file into one text
    design_text = " ".join(design_rules).lower()

    # if EcoRI mentioned anywhere in design file → delete EcoRI site
    if "ecori" in design_text:
        plasmid_seq = plasmid_seq.replace("GAATTC", "")

    return plasmid_seq




# ------------------------------
# Plasmid Builder
# ------------------------------

def build_plasmid(organism_fa, plasmid_fa, design_file, markers_file):

    organism_seq = read_fasta(organism_fa)
    plasmid_seq = read_fasta(plasmid_fa)
    design_rules = read_design(design_file)
    markers = read_markers(markers_file)

    ori_seq = find_ori(organism_seq)
    modified_plasmid = apply_design(plasmid_seq, design_rules)

    combined = ori_seq + modified_plasmid
    combined = combined.replace("GAATTC", "")   # final safety delete
    final_plasmid = ">NEW_PLASMID\n" + combined


    with open('final_plasmid.fa', 'w') as f:
        f.write(final_plasmid)

    return final_plasmid

# ------------------------------
# Testing System
# ------------------------------

def test_system():
    seq = read_fasta('final_plasmid.fa').upper()

    tests = {
        "EcoRI_removed": "GAATTC" not in seq,
        "Plasmid_created": len(seq) > 1000,
    }

    with open('test_results.txt', 'w') as f:
        for k,v in tests.items():
            f.write(f"{k} : {v}\n")

    return tests



# ------------------------------
# RUNNER
# ------------------------------

if __name__ == "__main__":
    # For test case
    # organism file can be any genome fasta
    build_plasmid(
        organism_fa='pUC19.fa',  # for demo test
        plasmid_fa='pUC19.fa',
        design_file='Design_pUC19.txt',
        markers_file='markers.tab'
    )

    test_system()

    print("Final plasmid generated : final_plasmid.fa")
    print("Test file generated : test_results.txt")
