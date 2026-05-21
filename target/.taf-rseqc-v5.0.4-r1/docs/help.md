taf-rseqc 5.0.4-r1

TAFFISH wrapper for RSeQC 5.0.4, a Python suite for RNA-seq quality-control
metrics from SAM/BAM alignments and BED/GTF annotations.

Usage:
  taf-rseqc [TAF-APP-OPTION]
  taf-rseqc bam_stat.py [RSEQC-ARGS...]
  taf-rseqc [RSEQC-SCRIPT.py] [RSEQC-ARGS...]
  taf-rseqc [BAM_STAT-OPTION] [BAM_STAT-ARGS...]

TAF app options:
  -h, --help       Show this help text
  -v, --version    Show package and command version
  --compile        Print generated shell code instead of running it
  --               Stop parsing TAFFISH wrapper options

Default upstream command:
  bam_stat.py

Help and version:
  taf-rseqc -- --version
  taf-rseqc -- --help
  taf-rseqc bam_stat.py --version
  taf-rseqc bam_stat.py --help
  taf-rseqc infer_experiment.py --help

Command mode:
  RSeQC is a script suite, so the clearest form is:

    taf-rseqc bam_stat.py -i sample.bam
    taf-rseqc infer_experiment.py -i sample.bam -r genes.bed

  Option-leading shorthand is forwarded to the default bam_stat.py command:

    taf-rseqc -- -i sample.bam
    taf-rseqc -i sample.bam

Recommended examples:
  taf-rseqc bam_stat.py -i sample.bam
  taf-rseqc infer_experiment.py -i sample.bam -r genes.bed
  taf-rseqc read_distribution.py -i sample.bam -r genes.bed
  taf-rseqc geneBody_coverage.py -i sample.bam -r genes.bed -o sample.gene_body
  taf-rseqc tin.py -i sample.bam -r genes.bed
  taf-rseqc read_GC.py -i sample.bam -o sample.gc
  taf-rseqc sc_seqLogo.py -i barcodes.fq.gz --iformat fq --oformat png -o barcodes

Packaged command groups:
  Mapping and BAM utilities:
    bam_stat.py, bam2fq.py, bam2wig.py, divide_bam.py, split_bam.py,
    split_paired_bam.py

  RNA-seq annotation and coverage:
    infer_experiment.py, read_distribution.py, geneBody_coverage.py,
    geneBody_coverage2.py, tin.py

  Read-level QC and plots:
    read_GC.py, read_NVC.py, read_quality.py, read_duplication.py,
    read_hexamer.py, clipping_profile.py, deletion_profile.py,
    insertion_profile.py, mismatch_profile.py

  Saturation, junctions, fragments, quantification, and single-cell helpers:
    RPKM_saturation.py, RNA_fragment_size.py, inner_distance.py,
    junction_annotation.py, junction_saturation.py, FPKM_count.py,
    FPKM-UQ.py, normalize_bigwig.py, overlay_bigwig.py, sc_bamStat.py,
    sc_editMatrix.py, sc_seqLogo.py, sc_seqQual.py

Runtime helpers:
  Rscript      Used by many RSeQC plot-generation paths
  htseq-count  Used by FPKM-UQ.py
  awk          Used by some single-cell summary helpers
  gzip         Used by compressed input and bam2fq.py compression paths

Inputs and outputs:
  Most modules use sorted SAM/BAM files. BAM commands often expect a .bai index
  next to the BAM file. Annotation-aware modules usually require BED12 gene
  models; FPKM-UQ.py requires GTF plus a TCGA-style gene information table.
  Outputs are usually text tables plus R scripts and PDF/PNG/JPEG plots.

Boundaries:
  This image does not bundle aligners, reference genomes, gene-model databases,
  Cell Ranger, samtools, or large annotation downloads. Users provide BAM/SAM,
  BED/GTF, chromosome-size, and gene-info files.

  UCSC wigToBigWig is not bundled. bam2wig.py can still produce WIG output; use
  the ucsc-kent app for reproducible BigWig conversion when needed.

Container:
  image: ghcr.io/taffish/rseqc:5.0.4-r1
  platforms: linux/amd64, linux/arm64

Upstream:
  project: RSeQC
  homepage: https://rseqc.sourceforge.net/
  pypi: https://pypi.org/project/RSeQC/5.0.4/
  license: GPL-3.0-or-later in the shipped source license
