# RSeQC

RSeQC reports RNA-seq quality metrics from read alignments and gene annotations.

RSeQC is developed by the [RSeQC project](https://rseqc.sourceforge.net/). [TAFFISH](https://taffish.com) maintains this package and its container images.

> If you find TAFFISH useful in your research, please [cite our paper](https://doi.org/10.1093/bioinformatics/btag825).

**TAFFISH Tool** · `rseqc` · `5.0.6-r1`

📖 **Documentation** — Find installation instructions and package help on [TAFFISH Hub](https://taffish.github.io/en/apps/rseqc/5.0.6-r1/).\
📦 **Container images** — Available on [Docker Hub](https://hub.docker.com/r/taffish/rseqc) and [GHCR](https://github.com/taffish/rseqc/pkgs/container/rseqc).

**[Installation](#installation) · [Quick Start](#quick-start) · [Usage](#usage) · [Inputs and Outputs](#inputs-and-outputs) · [Technical Details](#technical-details) · [Citation](#license-and-citation)**

## What's Included

RSeQC 5.0.6 defaults to `bam_stat.py` for alignment statistics. The suite includes scripts for bulk and single-cell data.

- `infer_experiment.py`, `read_distribution.py`, `geneBody_coverage.py` and `tin.py` assess strand orientation, read distribution, coverage and transcript integrity.
- Read quality tools include `read_GC.py`, `read_quality.py` and `read_duplication.py`. `junction_annotation.py` and `junction_saturation.py` inspect splice junctions.
- `sc_bamStat.py`, `sc_editMatrix.py`, `sc_seqLogo.py` and `sc_seqQual.py` handle single-cell data.
- `bam2wig.py` writes WIG files. Its optional BigWig conversion requires the external UCSC `wigToBigWig` program.

Reference annotations are separate. The `rseqc-resources` helper can install selected BED annotations from local files or by explicit network download.

## Installation

New to TAFFISH? [Install TAFFISH](https://github.com/taffish/taffish-docs/blob/main/en/quick-start.en.md#install-taffish) and prepare a supported container backend first.

Container platforms: `linux/amd64`, `linux/arm64`.

```sh
taf update
taf install rseqc 5.0.6-r1
```

## Quick Start

Place `sample.bam` in the working directory.

```sh
taf-rseqc-v5.0.6-r1 bam_stat.py -i sample.bam
```

Read the mapping statistics printed by `bam_stat.py`.

## Usage

RSeQC is a suite of scripts rather than a single `rseqc` executable. The wrapper keeps `bam_stat.py` as the default command so option-leading calls still work:

```bash
taf-rseqc -- --version
taf-rseqc -- -i sample.bam
```

For normal work, prefer command mode and name the RSeQC script explicitly:

```bash
taf-rseqc bam_stat.py -i sample.bam
taf-rseqc infer_experiment.py -i sample.bam -r genes.bed
taf-rseqc read_distribution.py -i sample.bam -r genes.bed
taf-rseqc geneBody_coverage.py -i sample.bam -r genes.bed -o sample.gene_body
taf-rseqc tin.py -i sample.bam -r genes.bed
taf-rseqc sc_seqLogo.py -i barcodes.fq.gz --iformat fq --oformat png -o barcodes
taf-rseqc sc_seqQual.py -i reads.fq.gz -o sample.qual --file-type png
```

`taf-rseqc --help` and `taf-rseqc --version` are TAFFISH wrapper-level options. Use `taf-rseqc bam_stat.py --help`, `taf-rseqc infer_experiment.py --help`, or `taf-rseqc -- --help` for upstream help.

### Upstream patch disclosure

This is RSeQC 5.0.6 with a maintainer-approved, two-line packaging patch in
`qcmodule/heatmap.py`: two string separators now generate actual newlines in R
scripts instead of literal backslash-n text. The original PyPI sdist and wheel
both contain this error. No matrix calculation, filtering, clustering, or
scientific algorithm is changed. The patch script checks the original file
SHA256 and exact occurrence counts, then records both file hashes.

The untouched sdist is retained at `/opt/rseqc/share/sources/rseqc-5.0.6.tar.gz`;
the patch is at `/opt/rseqc/share/patches/fix-heatmap.py`, and its receipt is at
`/opt/rseqc/share/doc/rseqc/heatmap-patch.txt`. All suite scripts now report
the package metadata version 5.0.6. The two affected plotting commands are
tested with and without heatmaps to compare their numerical CSV output.

### TAFFISH help

```sh
taf-rseqc-v5.0.6-r1 --help
```

See [this release on TAFFISH Hub](https://taffish.github.io/en/apps/rseqc/5.0.6-r1/) for the original help and, where available, structured guides, parameters and command previews.

## Inputs and Outputs

Most RSeQC modules consume sorted SAM/BAM files. BAM-based commands commonly expect a `.bai` index next to the BAM file. Annotation-aware modules usually require BED12 gene models; `FPKM-UQ.py` requires a GTF plus a TCGA-style gene information table. Keep BAM, BED/GTF, and output paths under the current working directory or otherwise mounted paths so the container can see them.

Many RSeQC commands write text tables plus an `.r` plotting script and a PDF/PNG/JPEG plot. `sc_seqQual.py` writes quality-count and quality-percentage matrices and, unless `--skip-heatmap` is used, a `pheatmap` figure. The image sets `MPLBACKEND=Agg` for headless Matplotlib use and includes the required R runtime.

## Technical Details

Release: [v5.0.6-r1](https://github.com/taffish/rseqc/tree/v5.0.6-r1) · [Package manifest](https://github.com/taffish/rseqc/blob/296ffec2542e0691d49d1f2893fcca1ddd2fd366/taffish.toml) · Image: `ghcr.io/taffish/rseqc:5.0.6-r1`

<details>
<summary>Package overview</summary>

TAFFISH wrapper for RSeQC 5.0.6, a Python command suite for RNA-seq quality-control metrics from SAM/BAM alignments and BED/GTF annotations.

Package identity:

- name: `rseqc`
- command: `taf-rseqc`
- kind: `tool`
- TAFFISH version: `5.0.6-r1`
- container image: `ghcr.io/taffish/rseqc:5.0.6-r1`
- upstream package: `RSeQC` 5.0.6 from PyPI
- default upstream command: `bam_stat.py`
- supported platforms: `linux/amd64`, `linux/arm64`

</details>

<details>
<summary>Installation notes and alternatives</summary>

```bash
taf install rseqc
```

or run the built wrapper directly during development:

```bash
taf build
TAFFISH_CONTAINER_BACKEND=podman target/taf-rseqc-v5.0.6-r1 bam_stat.py -i sample.bam
```

</details>

<details>
<summary>Packaged commands</summary>

The image installs all scripts shipped by the upstream RSeQC 5.0.6 source distribution:

- alignment and coverage: `bam_stat.py`, `bam2fq.py`, `bam2wig.py`, `divide_bam.py`, `split_bam.py`, `split_paired_bam.py`
- RNA-seq annotation checks: `infer_experiment.py`, `read_distribution.py`, `geneBody_coverage.py`, `geneBody_coverage2.py`, `tin.py`
- read-level QC: `read_GC.py`, `read_NVC.py`, `read_quality.py`, `read_duplication.py`, `read_hexamer.py`, `clipping_profile.py`, `deletion_profile.py`, `insertion_profile.py`, `mismatch_profile.py`
- saturation and fragments: `RPKM_saturation.py`, `RNA_fragment_size.py`, `inner_distance.py`, `junction_annotation.py`, `junction_saturation.py`
- quantification helpers: `FPKM_count.py`, `FPKM-UQ.py`
- BigWig utilities: `normalize_bigwig.py`, `overlay_bigwig.py`
- single-cell helpers: `sc_bamStat.py`, `sc_editMatrix.py`, `sc_seqLogo.py`, `sc_seqQual.py`

The container also includes `Rscript` and the R package `pheatmap` for RSeQC plot-generation paths, `htseq-count` for `FPKM-UQ.py`, GNU `awk` for single-cell summary helpers, and Python dependencies including `pysam`, `bx-python`, `numpy`, `pandas`, `pyBigWig`, `matplotlib`, and `logomaker`. `numpy` is kept on the 1.x ABI line so the Debian `pyBigWig` and `HTSeq` helper packages remain compatible on both amd64 and arm64.

The upstream documentation copied into the image is normalized to root-owned files so rootless Podman can pull the image without requiring unusual subuid/subgid mappings.

</details>

<details>
<summary>Boundaries</summary>

This app packages the RSeQC command suite and its direct runtime helpers. It does not bundle RNA-seq aligners, reference genomes, gene-model databases, Cell Ranger, samtools, UCSC browser data, or large annotation downloads. Users must provide the appropriate BAM/SAM, BED/GTF, chromosome-size, and gene-information files. Compatible reference annotations remain the user's choice. A separate optional helper can prepare fixed, reusable BED annotations; analysis does not implicitly download them.

Upstream exposes `--install-r-deps` for installing a missing `pheatmap`, but that online recovery path should not normally be used here because `pheatmap` is already bundled. Use `--skip-heatmap` only when matrix output without an R-rendered heatmap is intentional.

`bam2wig.py` can write WIG output and upstream code can try to call UCSC `wigToBigWig` for BigWig conversion. `wigToBigWig` is not bundled here because the common upstream binary is platform-specific; use the separate `ucsc-kent` app if you need a reproducible BigWig conversion step.

RSeQC 5.0.6's source license and updated classifier identify GPL version 3 or later.
The upstream metadata records `GPL-3.0-or-later`; the TAFFISH packaging repository
uses Apache-2.0. That packaging license does not relicense RSeQC or its
dependencies, whose original notices remain in the image. Reference-data terms
are separate from software licensing.

</details>

<details>
<summary>Backends, plots and operational boundaries</summary>

Select Docker, Podman or Linux Apptainer with
`TAFFISH_CONTAINER_BACKEND=docker|podman|apptainer`; installed-user examples
are in `docs/help.md`. Native image platforms are linux/amd64 and linux/arm64.
A writable project directory holds outputs; the installation tree and shared
references are read-only. Disposable Python/Matplotlib caches use /tmp.
`TAFFISH_ENV=TAFFISH` and `TAFFISH_NAME=rseqc` identify the environment.

This is a CLI suite producing static PNG/PDF plots, not a GUI or web service.
Official package entry points, optional dependencies, recommended installation
and documentation expose no supported interactive companion requiring inclusion.
There is no display, GPU or port requirement. Data with a constant/empty edit
matrix may not define a usable pheatmap color scale; keep the upstream matrix-only
`--skip-heatmap` path when appropriate. The newline patch does not change this
upstream boundary or invent values to make a plot.
For very small matrices, the upstream default cell size can also crowd or clip
the color legend. Use the existing layout controls, for example
`sc_editMatrix.py ... --cell-height 180 --cell-width 72 --font-size 8` for a
one-row matrix; a four-row quality matrix was checked with
`sc_seqQual.py ... --cell-height 40 --cell-width 24 --font-size 8 --no-num`.
These are explicit plotting options, not changes to default upstream algorithms
or a custom TAFFISH report.

</details>

<details>
<summary>Optional reusable reference resources</summary>

The fixed catalog in `docker/resources.json` contains independent compressed BED
members, not a default database or a mandatory whole-family download:

| Explicit selector | Reference | Compressed bytes |
| --- | --- | ---: |
| `hg38-gencode-v47` | Human GRCh38/hg38 GENCODE V47 | 14,506,262 |
| `grcm39-gencode-m36` | Mouse GRCm39/mm39 GENCODE M36 | 9,357,328 |

These are official RSeQC SourceForge BED downloads. Each member records its URL,
version, assembly, size, SHA256 and source/license links. GENCODE data are open
access under the original data-owner terms, including attribution; do not apply
the app's GPL to these data. See [GENCODE data access](https://www.gencodegenes.org/pages/data_access.html),
[EMBL-EBI terms](https://www.ebi.ac.uk/about/terms-of-use/) and
[UCSC data licensing](https://genome.ucsc.edu/license/).
Other housekeeping, cancer-gene and user annotations are not silently included.
Matching the reference to the BAM assembly and scientific task remains a user decision.

`rseqc-resources list` shows selectors; `install --member ID --dry-run`
reports bytes, identity and license without writes/downloads.
`install --member ID --resource-root ROOT --allow-network` explicitly permits
network acquisition; use `--source-dir DIR` for exact offline files.
Repeat `--member` to select several members. A custom schema-1 catalog can
describe other fixed resources; its provenance/license declarations are supplied
by its author and are not an upstream authenticity guarantee.

Personal default: `$HOME/.local/share/taffish/resources/rseqc`.
Site defaults: `/usr/local/share/taffish/resources/rseqc`, then
`/opt/taffish/resources/rseqc`. An administrator may create a site directory and
install once using any backend; ordinary users reuse these resources read-only,
with directory traversal and read access. The helper never runs sudo, creates host-wide roots or changes their
ownership. Prepared member directories are 0755 and files 0644. Retained partial
downloads are private 0700; do not share staging files.

Discovery checks `TAFFISH_RSEQC_RESOURCE_PATH` first, then personal and site
paths. A valid root symlink is resolved to its physical directory. Empty,
dangling, corrupt or higher-priority invalid roots fail closed instead of falling
back silently. Host Python 3 runs the same isolated validator used by the helper;
a current checksum/size/receipt/READY check precedes the read-only /references
bind. `TAFFISH_RSEQC_RESOURCE_AUTO_MOUNT=0` disables this discovery for setup or
manual mounting. Help includes Docker/Podman/Apptainer setup and read-only
fallback commands; a host lacking Python can disable discovery, mount explicitly
and run the container helper's `verify` before use.

Installation uses an exclusive lock and same-filesystem private staging, checks
space (the full selected member plus a 16 MiB margin), and promotes without replacing
any existing target. Complete verified members are idempotent. Interrupted
downloads retain boundedly cleaned child processes and resumable partial bytes;
zero-byte partials are valid retry starting points. Bad hashes, unexpected
symlinks, corrupt receipts and existing mismatched targets stop installation.
There is no destructive --force option: inspect a failed target or choose a new
root. Failure never removes previously installed members. HTTPS availability
is an upstream dependency, not a promise that a fixed URL lasts forever.

References stay compressed and immutable in shared storage. Decompress the
selected BED into your project using `taf-rseqc gzip -dc ... > genes.bed`;
analysis receives that explicit BED, not an automatically chosen annotation.
Shared preparation is resource management, not validation of a real scientific
dataset.

</details>

<details>
<summary>Build and validation contract</summary>

Build from the repository root with `docker build -f docker/Dockerfile .`,
matching the canonical Action. Its native amd64/arm64 runners are used unchanged.
Build-time checks are stable identity/help/import/tiny BAM checks; plotting,
resource transactions and backend-specific behavior are runtime checks.

The base image and RSeQC archive are hash-pinned; Debian package repositories
and transitive PyPI resolution can still drift. Dockerfile comments identify
these points and repair expectations. The image stores resolved pip/dpkg
inventories, licenses and original source; these receipts are not a complete
future rebuild lock. Runtime-only environments omit download caches and NumPy
headers. Final size and current validation receipts belong in release notes.

The release gate covers fresh offline combined/individual command existence,
every manifest smoke mode, Docker/Podman read-only-root proxies, a read-only
Apptainer SIF made from the same amd64 OCI, and actual frozen-wrapper persistent
binds. Native architecture evidence and backend evidence are separate axes.
Synthetic BAM/FASTQ tests are software packaging checks, not a full scientific
correctness benchmark. No release is published by local validation alone.

</details>

## License and Citation

TAFFISH packaging: `Apache-2.0`.

Upstream license information: GPL-3.0-or-later.

### Upstream

- Homepage and manual: <https://rseqc.sourceforge.net/>
- Source repository: <https://github.com/liguowang/RSeQC>
- Matching Git tag: <https://github.com/liguowang/RSeQC/tree/v5.0.6>
- PyPI release: <https://pypi.org/project/RSeQC/5.0.6/>
- Source archive used here: <https://files.pythonhosted.org/packages/b3/5d/d2b5a081b28763337630029823c377b94105ea7ff50d39448082d3c253ef/rseqc-5.0.6.tar.gz>
- Source SHA256: `b361a45ef4a9bb90e926d19abc7801b840897ccad4627f41750972d8cf18cad7`
- Citation: Wang, L., Wang, S., and Li, W. 2012. RSeQC: quality control of RNA-seq experiments. Bioinformatics. DOI: `10.1093/bioinformatics/bts356`; PMID: `22743226`.
- TIN citation: Wang et al. 2016. Measure transcript integrity using RNA-seq data. BMC Bioinformatics. DOI: `10.1186/s12859-016-0922-z`.

### Citing TAFFISH

Han K et al. [TAFFISH: shell-native command-level reproducibility for bioinformatics](https://doi.org/10.1093/bioinformatics/btag825). *Bioinformatics*. 2026;42(12):btag825.
