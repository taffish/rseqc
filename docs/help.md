rseqc 5.0.6-r1

RNA-seq alignment metrics, annotation checks and static QC plots.
Run from your project directory. Keep inputs, BAM indexes and outputs there,
or bind other directories explicitly. Match BED/GTF and BAM genome assemblies.

Quick start:
  taf-rseqc bam_stat.py -i sample.bam
  taf-rseqc infer_experiment.py -i sample.bam -r genes.bed
  taf-rseqc read_distribution.py -i sample.bam -r genes.bed
  taf-rseqc geneBody_coverage.py -i sample.bam -r genes.bed -o sample
  taf-rseqc tin.py -i sample.bam -r genes.bed
  taf-rseqc read_GC.py -i sample.bam -o sample

FASTQ and single-cell plots
  taf-rseqc sc_seqQual.py -i reads.fq.gz -o quality --file-type png
  taf-rseqc sc_seqLogo.py -i barcodes.fq.gz --iformat fq --oformat png -o logo
  taf-rseqc sc_editMatrix.py -i cells.bam -o edits --file-type png
  sc_editMatrix needs the upstream-required barcode/UMI tags in its input BAM.
  R, pheatmap and headless plotting are included; no display server is needed.
  Use --skip-heatmap only when matrix-only output is intentional.
  Tiny matrices can crowd the default heatmap legend. For a one-row edit matrix,
  try --cell-height 180 --cell-width 72; adjust --font-size as needed.

Inputs and outputs
  Most alignment tasks need sorted BAM and a neighbouring .bai; gene models
  normally use BED12. FPKM-UQ.py needs matching GTF and gene-information files.
  Output prefixes produce tables, R scripts and PDF/PNG plots in your project.
  Gene-body coverage needs suitable full-length transcripts and adequate reads.
  For WIG-to-BigWig conversion use the separate ucsc-kent app.

Choose a backend
  TAFFISH_CONTAINER_BACKEND=docker taf-rseqc bam_stat.py -i sample.bam
  TAFFISH_CONTAINER_BACKEND=podman taf-rseqc bam_stat.py -i sample.bam
  TAFFISH_CONTAINER_BACKEND=apptainer taf-rseqc bam_stat.py -i sample.bam
  Apptainer requires Linux. Docker/Podman support native amd64 and arm64.

Optional shared reference BED files
  References are not bundled; your own compatible BED/GTF remains supported.
  Select a catalog member explicitly; never select an assembly automatically.
  taf-rseqc rseqc-resources list
  taf-rseqc rseqc-resources install --member hg38-gencode-v47 --dry-run
  Other bundled selector: grcm39-gencode-m36. No default whole-catalog download.
  Set root to a writable host directory, then use ONE backend command:
  root="$HOME/.local/share/taffish/resources/rseqc"; mkdir -p "$root"
  TAFFISH_CONTAINER_BACKEND=docker TAFFISH_RSEQC_RESOURCE_AUTO_MOUNT=0 TAFFISH_DOCKER_RUN_ARGS="-v $root:/resource-install" taf-rseqc rseqc-resources install --member hg38-gencode-v47 --resource-root /resource-install --allow-network
  TAFFISH_CONTAINER_BACKEND=podman TAFFISH_RSEQC_RESOURCE_AUTO_MOUNT=0 TAFFISH_PODMAN_RUN_ARGS="-v $root:/resource-install" taf-rseqc rseqc-resources install --member hg38-gencode-v47 --resource-root /resource-install --allow-network
  TAFFISH_CONTAINER_BACKEND=apptainer TAFFISH_RSEQC_RESOURCE_AUTO_MOUNT=0 TAFFISH_APPTAINER_RUN_ARGS="--bind $root:/resource-install" taf-rseqc rseqc-resources install --member hg38-gencode-v47 --resource-root /resource-install --allow-network
  Network download requires --allow-network. For offline install, use
  --source-dir pointing to mounted exact catalog files instead.
  Existing verified members are reused. A corrupt member is never overwritten.
  Retained partials resume on retry; inspect errors before choosing a new root.

Use prepared references
  Host Python 3 is needed for automatic integrity validation.
  Discovery: TAFFISH_RSEQC_RESOURCE_PATH, personal path above, then
  /usr/local/share/taffish/resources/rseqc and /opt/taffish/resources/rseqc.
  Administrators can install once at a site path; ordinary users reuse read-only.
  taf-rseqc gzip -dc /references/hg38-gencode-v47/hg38_GENCODE_V47.bed.gz > genes.bed
  taf-rseqc infer_experiment.py -i sample.bam -r genes.bed
  An invalid explicit or higher-priority root fails; it does not silently fall
  back to another reference. Set TAFFISH_RSEQC_RESOURCE_PATH to choose a root.
  Disable discovery for setup/manual mounts: TAFFISH_RSEQC_RESOURCE_AUTO_MOUNT=0.

Manual read-only mount (use ONE command; root is an already verified host root)
  TAFFISH_CONTAINER_BACKEND=docker TAFFISH_RSEQC_RESOURCE_AUTO_MOUNT=0 TAFFISH_DOCKER_RUN_ARGS="-v $root:/references:ro" taf-rseqc rseqc-resources verify --member hg38-gencode-v47 --resource-root /references
  TAFFISH_CONTAINER_BACKEND=podman TAFFISH_RSEQC_RESOURCE_AUTO_MOUNT=0 TAFFISH_PODMAN_RUN_ARGS="-v $root:/references:ro" taf-rseqc rseqc-resources verify --member hg38-gencode-v47 --resource-root /references
  TAFFISH_CONTAINER_BACKEND=apptainer TAFFISH_RSEQC_RESOURCE_AUTO_MOUNT=0 TAFFISH_APPTAINER_RUN_ARGS="--bind $root:/references:ro" taf-rseqc rseqc-resources verify --member hg38-gencode-v47 --resource-root /references
  Keep the same backend/mount settings for subsequent reference reads.
  For paths containing spaces, quote the complete mount argument inside RUN_ARGS.

More help
  taf-rseqc --version                 Installed wrapper version
  taf-rseqc -- --version              Default upstream command version
  taf-rseqc bam_stat.py --help         Upstream command options
  taf-rseqc sc_seqQual.py --help       Plot options
  taf-rseqc rseqc-resources --help     Resource setup options
  https://rseqc.sourceforge.net/
  https://github.com/taffish/rseqc
