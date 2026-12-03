#!/bin/bash

## annotator 0.0.12 ##

annotator \
--input inputs/WT3P.01v02.IDR.out.0102merged.bed \
--output outputs/WT3P.01v02.IDR.out.0102merged.bed.annotated \
--gtfdb inputs/gencode.v19.annotation.gtf.db \
--species hg19

annotator \
--input inputs/WTSS.01v02.IDR.out.0102merged.bed \
--output outputs/WTSS.01v02.IDR.out.0102merged.bed.annotated \
--gtfdb inputs/gencode.v19.annotation.gtf.db \
--species hg19
