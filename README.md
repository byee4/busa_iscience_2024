# Transcriptome regulation by PARP13 in basal and antiviral states in human cells

Busa VF, Ando Y, Aigner S, Yee BA, Yeo GW, Leung AKL. *iScience* 27(4):109251 (2024).
DOI: [10.1016/j.isci.2024.109251](https://doi.org/10.1016/j.isci.2024.109251)

This repository holds B. Yee's processing code for the PARP13 eCLIP-seq and RNA-seq data in the paper:
pipeline manifests, peak reproducibility (IDR) and annotation, featureCounts, DESeq2 manifests, and the
notebook that built the gene-level table of RPKM and DESeq2 values given to V. Busa. The figures
themselves were made by V. Busa in R (see "Co-author analyses").

## Data

| Accession | Content |
|---|---|
| GEO [GSE215251](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215251) (SuperSeries; SubSeries GSE215249, GSE215250) | 8 RNA-seq samples (GSM6630361-68, SA-KO3P1 ... SA-WTSS2; FASTQ + strand-specific bigWigs) and 8 eCLIP samples (GSM6630369-76, WT IP + size-matched input, ssRNA and 3p-RNA, 2 replicates; FASTQ only, no processed files) |
| BioProject PRJNA889426 | SRA runs for the above |
| GEO GSE104949 (Choudhury et al.) | TRIM25 CLIP, used by V. Busa (Fig 5) |
| GEO GSE106493 (Kaewsapsak et al.) | APEX-RIP, used by V. Busa (Fig 3D) |

## Contents

Paths mirror `permanent_data/` of the project folder on TSCC.

| File | What it does | Feeds |
|---|---|---|
| `eCLIP-0.2.2/pipeline_outputs/ECLIP_parp13_INPUT.yaml` | YeoLab eCLIP pipeline manifest (`wf_get_peaks_scatter_pe`), WT ssRNA/3p-RNA IP + SMInput, 2 replicates, hg19 | eCLIP BAMs and CLIPper peaks; FASTQ names match the GEO eCLIP md5 sheet |
| `eCLIP-0.2.2/00_idr/WTSS_eclipidrmergepeaks.yaml`, `WT3P_eclipidrmergepeaks.yaml` | Reproducible peaks (IDR + input normalization + merge, `eclipidrmergepeaks` 0.0.5) | `WTSS.01v02.IDR.out.0102merged.bed` (1,405 peaks), `WT3P...` (1,950 peaks) |
| `eCLIP-0.2.2/01_annotate/run_annotator.sh` | Gene/region annotation of the reproducible peaks (annotator 0.0.12, GENCODE v19) | `WTSS_peaks.tsv` / `WT3P_peaks.tsv` sent to V. Busa 2018-11-29; the input to Fig 2A-B, 3A-D, 5A-G and the peak/gene counts in the text |
| `eCLIP-0.2.2/02_target_overlap/target_overlap.py` | Overlap of target genes between ssRNA and 3p-RNA (V. Busa's `03ad_target_summary.R` logic, in Python), on the unedited annotator output | Fig 3A: 519 shared / 211 ssRNA-only / 494 3p-RNA-only (published 518/212/495; see note below) |
| `RNASEQ/rnaseq-0.0.1/process/wf_rnaseqscatter_se_rep2.yaml`, `inputs/adapters.fasta` | YeoLab single-end RNA-seq pipeline (`rnaseqse` 0.0.1, `wf_rnaseqscatter_se`), 8 samples (SA-*) | GEO bigWigs GSM6630361-68 (16/16 md5 identical); BAMs for featureCounts |
| `RNASEQ/rnaseq-0.0.1/02_featurecounts/run_subreadfeaturecounts_rep2.sh` | featureCounts (GENCODE v19, `-s 2 -M`) | `counts.rep2.txt` |
| `RNASEQ/rnaseq-0.0.1/03_diffexp/r2_*.yaml`, `inputs/conditions.rep2.txt`, `run_all.sh` | DESeq2 contrasts (KO vs WT ss/3p/all, 3p vs ss WT/KO/all) | `biorep2_*.diffexp.txt` |
| `integrated/Supplemental_tables/make_supplemental_table.ipynb` | Merges RPKM (from featureCounts) and DESeq2 log2FC/padj per gene, gene names, ISG/ER flags | `supplementary_table.tsv` (2018-03-07), which V. Busa used as "PARP13 Table of Values.csv": RPKM columns feed the ICA (Fig 1D, all 15,966 genes in her ICA output match); "SET 2 KO vs WT SS log2FoldChange" feeds Fig 2B (re-running her comparison on this table gives 187 3'UTR vs 241 CDS single-region genes, Wilcoxon p=0.0033, matching the figure's "**"); the table's gene list is also the background gene universe for her Fig 3D Fisher tests and Fig 5 |

"SET 2" / `rep2` / `biorep2` in file and column names means the 2016 RNA-seq library set (SA-* samples), which is
the set in GEO and in the paper.

## Tools and versions

Taken from the run outputs, not from module or path names.

- eCLIP: YeoLab eCLIP pipeline run from `eclip/0.2.2` (run marker `VERSION-0.2.1`), Nov 2018; STAR 2.4.0j (BAM `@PG`, `Log.out`); cutadapt 1.14; CLIPper; IDR via `eclipidrmergepeaks` 0.0.5; annotator 0.0.12.
- RNA-seq: YeoLab `rnaseqse` pipeline 0.0.1, Feb 2018; STAR 2.5.2b (BAM `@PG`); cutadapt 1.15; featureCounts (Subread) 1.5.3; DESeq2 via the YeoLab `DESeq2.cwl` wrapper (version not recorded in outputs).
- Notebook: Python 2 kernel with pandas, gffutils, `clip_analysis` (YeoLab).

## Notes on the paper text

- STAR version. Methods, "eCLIP-seq data analysis": "reads were mapped to the human genome (hg19) using STAR (v2.4.0i)". The BAM headers and STAR logs say STAR 2.4.0j.
- Peak background. Methods, "eCLIP-seq data analysis": "Binding cluster (peak) identification was performed on usable reads via CLIPper ... using PARP13 KO eCLIP reads as background signal." The peaks used in the paper (1,405 ssRNA and 1,950 3p-RNA peaks; Results, "PARP13 suppresses PARP13.1, but not PARP13.2, translation in the absence of an antiviral response") are the IDR-merged peaks normalized to each sample's size-matched input; no KO subtraction was applied in this run. An earlier (Feb 2018) analysis subtracted KO peaks, and a Sept 2022 check on a rerun with eCLIP pipeline 0.7.0 found that subtracting KO reproducible peaks would remove 2 of 1,627 (3p-RNA) and 1 of 1,101 (ssRNA) WT reproducible peaks. The GEO data processing text also describes input normalization.
- Gene counts. "ssRNA-treated samples showed 1,405 peaks across 730 genes, and 3p-RNA-treated samples showed 1,950 peaks across 1,013 genes." The peak counts are the line counts of the annotated peak files; the gene counts follow V. Busa's filter that drops peaks annotated to more than one gene name. Results, "The antiviral response shifts PARP13 target localization, but not its binding preferences": "Based on our eCLIP-seq data, 518 PARP13 targets were common across samples, but 212 PARP13 targets were unique to ssRNA-treated cells and 495 targets were unique to 3p-RNA-treated cells (Figure 3A)" and "Of the 495 unique PARP13-bound targets identified in 3p-RNA-treated cells, 489 remain expressed in ssRNA-treated cells". These overlap counts come from V. Busa's copy of `WTSS_peaks.tsv`, in which she renamed MARCH6 to MARCHF6 in 3 rows (chr5:10417387, 10426516, 10433972) but not in `WT3P_peaks.tsv`, so MARCH6 drops out of the overlap. `eCLIP-0.2.2/02_target_overlap/target_overlap.py` uses the unedited annotator output and gives 519 shared / 211 ssRNA-only / 494 3p-RNA-only (730 and 1,013 genes are unchanged). The version at commit 502fb54 repeats the WTSS-only rename and reproduces the published 518/212/495 exactly. See issue #1.
- RNA-seq pipeline. Methods, "RNA-seq analysis": "Adaptor-trimmed FASTQ RNA-seq reads were aligned using Bowtie2. Rsubread was used to identify genes corresponding to the peak loci, and DESeq2 was used to determine which transcripts were differentially expressed (FDR <0.05, fold-change >2)." This describes V. Busa's own analysis behind Fig 1A-B (co-author code). Fig 1D (ICA) and Fig 2B instead used the values in this repo: STAR 2.5.2b alignment, featureCounts 1.5.3 (`-s 2 -M`) counts and RPKM, and DESeq2 via `DESeq2.cwl`.
- eCLIP sequencing mode. Methods, "eCLIP-seq experimental procedures analysis": "Samples were sequenced to >20M read depth in single-end mode on an Illumina HiSeq instrument." The eCLIP manifest uses read1/read2 FASTQs with inline barcodes (A01/B06, C01/D8f) and the paired-end eCLIP workflow (`eCLIP_pairedend`, `wf_get_peaks_scatter_pe`), and the GEO md5 sheet lists R1 and R2 files: the libraries were sequenced paired-end. Peaks were called on R2 (GEO: "R2 was extracted from aligned reads using samtools view (-f 128)").
- GEO RNA-seq processing text. GEO lists cutadapt 1.14 and STAR 2.4.0j for the RNA-seq; the 16 deposited bigWigs are md5-identical to the `rnaseqse` 0.0.1 outputs, which used cutadapt 1.15 and STAR 2.5.2b. The adapter list in GEO matches `inputs/adapters.fasta`.

## Unpublished samples

A 2015 RNA-seq library set (`ko_3p_*`, `ko_ss_*`, `wt_3p_*`, `wt_ss_*`; "SET 1" / `rep1`) was processed alongside the published set.
It is not in GEO or the paper. The first commit has the files as run; the second commit removes the SET 1
manifests (`wf_rnaseqscatter_se_rep1.yaml`, `run_subreadfeaturecounts_rep1.sh`, `r1_*.yaml`,
`conditions.rep1.txt`, and their lines in `run_all.sh`). `make_supplemental_table.ipynb` still reads
`counts.rep1.txt` and `biorep1_*` files by glob, so its output table has SET 1 columns; the paper uses only SET 2.

## Co-author analyses (not included)

| Analysis | Co-author | Code |
|---|---|---|
| RNA-seq alignment (Bowtie2), Rsubread counts, DESeq2 (Fig 1A-B, Table S1, DEG overlaps), ICA and GO (Fig 1D-F), eCLIP region proportions (Fig 2A-B), target overlap and APEX-RIP localization (Fig 3A, 3D), dinucleotide (compseq) and HOMER motifs (Fig 3B-C), TRIM25 overlap and nearBynding (Fig 5A-G), qPCR/RIP/luciferase/siRNA plots | Veronica F. Busa | Public repo [vbusa1/PARP13_manuscript](https://github.com/vbusa1/PARP13_manuscript); not found on TSCC |
| eCLIP and RNA-seq library preparation | Stefan Aigner | Wet lab; no code |
| qPCR, western blots, co-IP, luciferase | V. F. Busa, Y. Ando | Wet lab |

## Other notes

- Notebook outputs are cleared (outputs removed, execution counts reset, cell metadata emptied); code is otherwise unmodified.
- Absolute paths (`/projects/ps-yeolab*`, `/home/bay001`, `/oasis/tscc/...`) refer to TSCC storage at UCSD and are kept as run.
- Raw data on TSCC: RNA-seq FASTQs in `/tscc/projects/ps-yeolab4/seqdata/20160606_stefan_parp13/`; eCLIP FASTQs in `/tscc/projects/ps-yeolab4/seqdata/igm-storage1.ucsd.edu/160621_K00180_0212_AH7VCTBBXX/Data/Fastq_v2` and `Fastq_v3`. Processed outputs are under `/tscc/projects/ps-yeolab3/bay001/parp13_ago2_20180201/permanent_data/` (`eCLIP-0.2.2/`, `RNASEQ/rnaseq-0.0.1/`, `integrated/`).
- Not recovered: the code behind the RNA-seq 3'UTR read ratios in the text ("PARP13.1 showed a 4.4-fold increase ... PARP13.2 showed a 31.2-fold increase", Results) and the k-mer analysis named in Methods (`kmerdiff.py`).
