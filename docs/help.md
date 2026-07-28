taf-rseqc 5.0.5-r1

TAFFISH wrapper for RSeQC 5.0.5, a Python suite for RNA-seq quality-control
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
  taf-rseqc bam_stat.py --help
  taf-rseqc infer_experiment.py --help

Version labels:
  The PyPI package and bam_stat.py report 5.0.5. The matching Git tag is
  v5.05, and several individual scripts report 5.05. They are the same release.

Command mode:
  Name the RSeQC script explicitly. Option-leading shorthand is forwarded to
  the default bam_stat.py command: taf-rseqc -- -i sample.bam

Recommended examples:
  taf-rseqc infer_experiment.py -i sample.bam -r genes.bed
  taf-rseqc read_distribution.py -i sample.bam -r genes.bed
  taf-rseqc geneBody_coverage.py -i sample.bam -r genes.bed -o sample.gene_body
  taf-rseqc tin.py -i sample.bam -r genes.bed
  taf-rseqc read_GC.py -i sample.bam -o sample.gc
  taf-rseqc sc_seqLogo.py -i barcodes.fq.gz --iformat fq --oformat png -o barcodes
  taf-rseqc sc_seqQual.py -i reads.fq.gz -o sample.qual --file-type png

Packaged command groups:
  Mapping: bam_stat.py, bam2fq.py, bam2wig.py, divide_bam.py, split_bam.py
  Annotation: infer_experiment.py, read_distribution.py, geneBody_coverage.py,
    geneBody_coverage2.py, tin.py
  Read QC: read_GC.py, read_NVC.py, read_quality.py, read_duplication.py,
    read_hexamer.py, clipping/deletion/insertion/mismatch_profile.py
  Other groups include saturation, junction, fragment, quantification,
    BigWig, and sc_bamStat/sc_editMatrix/sc_seqLogo/sc_seqQual helpers.

Runtime helpers:
  Rscript      Used by many RSeQC plot-generation paths
  pheatmap     Preinstalled for sc_seqQual.py and sc_editMatrix.py heatmaps
  htseq-count  Used by FPKM-UQ.py
  awk          Used by some single-cell summary helpers
  gzip         Used by compressed input and bam2fq.py compression paths

Inputs and outputs:
  Most modules use sorted SAM/BAM files. BAM commands often expect a .bai index
  next to the BAM file. Annotation-aware modules usually require BED12 gene
  models; FPKM-UQ.py requires GTF plus a TCGA-style gene information table.
  Outputs are usually text tables plus R scripts and PDF/PNG/JPEG plots.
  sc_seqQual.py produces count/percentage matrices and a pheatmap figure;
  --skip-heatmap intentionally requests matrix-only output.

Boundaries:
  This image does not bundle aligners, reference genomes, gene-model databases,
  Cell Ranger, samtools, or large annotation downloads. Users provide BAM/SAM,
  BED/GTF, chromosome-size, and gene-info files. No RSeQC-specific database is
  required, and packaged QC paths run offline.

  Upstream --install-r-deps can download a missing pheatmap package, but it is
  already included here and that online recovery path is normally unnecessary.

  UCSC wigToBigWig is not bundled. bam2wig.py can still produce WIG output; use
  the ucsc-kent app for reproducible BigWig conversion when needed.

Container:
  image: ghcr.io/taffish/rseqc:5.0.5-r1
  platforms: linux/amd64, linux/arm64

Upstream:
  project: RSeQC
  homepage: https://rseqc.sourceforge.net/
  repository: https://github.com/liguowang/RSeQC
  tag: v5.05
  pypi: https://pypi.org/project/RSeQC/5.0.5/
  license: GPL-3.0-or-later in the shipped source license
