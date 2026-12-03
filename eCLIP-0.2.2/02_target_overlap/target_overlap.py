#!/usr/bin/env python3
"""Fig 3A: overlap of PARP13 target genes between ssRNA- and 3p-RNA-treated WT cells.

Same logic as V. Busa's 03ad_target_summary.R (vbusa1/PARP13_manuscript): drop peaks annotated
to more than one gene name (column 8 contains ","), then compare the sets of unique gene names.

Usage (from this folder):
    python3 target_overlap.py
"""
import argparse

ANNOTATED = '../01_annotate/outputs/{}.01v02.IDR.out.0102merged.bed.annotated'


def target_genes(path, rename=None):
    genes = set()
    with open(path) as f:
        for line in f:
            gene = line.rstrip('\n').split('\t')[7]
            if ',' in gene:
                continue
            if rename:
                gene = rename.get(gene, gene)
            genes.add(gene)
    return genes


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--ss', default=ANNOTATED.format('WTSS'))
    parser.add_argument('--p3', default=ANNOTATED.format('WT3P'))
    args = parser.parse_args()

    # V. Busa's copy of WTSS_peaks.tsv renames MARCH6 to MARCHF6 (3 rows); WT3P_peaks.tsv is unedited.
    # Applied here to reproduce the published Fig 3A counts (518 shared / 212 ssRNA-only / 495 3p-RNA-only).
    ss = target_genes(args.ss, rename={'MARCH6': 'MARCHF6'})
    p3 = target_genes(args.p3)

    print(f'ssRNA genes\t{len(ss)}')
    print(f'3p-RNA genes\t{len(p3)}')
    print(f'shared\t{len(ss & p3)}')
    print(f'ssRNA only\t{len(ss - p3)}')
    print(f'3p-RNA only\t{len(p3 - ss)}')


if __name__ == '__main__':
    main()
