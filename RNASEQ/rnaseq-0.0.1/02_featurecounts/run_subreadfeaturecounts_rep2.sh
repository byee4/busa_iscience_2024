#!/bin/bash

subreadfeaturecounts \
-a /projects/ps-yeolab/genomes/hg19/gencode_v19/gencode.v19.annotation.gtf \
-o outputs/counts.rep2.txt \
-s 2 \
-M \
inputs/SA*.bam
