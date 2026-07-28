ARG RSEQC_VERSION=5.0.5
ARG RSEQC_SDIST_URL=https://files.pythonhosted.org/packages/ca/45/21da17c7e0779b642993f1dae82c6535648f6f6fc589204d257fb9bfb69a/rseqc-5.0.5.tar.gz
ARG RSEQC_SDIST_SHA256=c3f757e5f384004678c10cbc830355e841f5d5db850fc5b131c2e872afe9d516

FROM debian:12-slim

ARG RSEQC_VERSION
ARG RSEQC_SDIST_URL
ARG RSEQC_SDIST_SHA256

ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONNOUSERSITE=1
ENV PYTHONDONTWRITEBYTECODE=1
ENV PIP_NO_CACHE_DIR=1
ENV MPLBACKEND=Agg

RUN set -eux; \
    for attempt in 1 2 3; do \
      if apt-get -o Acquire::Retries=3 update \
       && apt-get -o Acquire::Retries=3 install -y --no-install-recommends \
            bash \
            bzip2 \
            ca-certificates \
            curl \
            file \
            fontconfig \
            fonts-dejavu-core \
            gawk \
            gzip \
            libc-bin \
            libgfortran5 \
            python3 \
            python3-htseq \
            python3-pip \
            python3-pybigwig \
            python3-venv \
            r-base-core \
            r-cran-pheatmap \
            tar \
            xz-utils; then \
        break; \
      fi; \
      if [ "$attempt" = "3" ]; then exit 1; fi; \
      apt-get clean; \
      rm -rf /var/lib/apt/lists/*; \
      sleep 5; \
    done; \
    rm -rf /var/lib/apt/lists/*

RUN set -eux; \
    python3 -m venv --system-site-packages /opt/rseqc/venv

ENV PATH=/opt/rseqc/venv/bin:${PATH}

WORKDIR /tmp/build

RUN set -eux; \
    python -m pip install --no-cache-dir --upgrade \
      "pip==26.1.1" \
      "setuptools==82.0.1" \
      "wheel==0.47.0" \
      "numpy<2"; \
    curl -fsSL -o rseqc.tar.gz "${RSEQC_SDIST_URL}"; \
    echo "${RSEQC_SDIST_SHA256}  rseqc.tar.gz" | sha256sum -c -; \
    mkdir rseqc-src; \
    tar --no-same-owner -xzf rseqc.tar.gz -C rseqc-src --strip-components=1; \
    python -m pip install --no-cache-dir --only-binary=:all: --no-build-isolation ./rseqc-src; \
    python -m pip check; \
    install -d /opt/rseqc/share/doc/rseqc/upstream-doc /opt/rseqc/share/licenses/rseqc; \
    install -m 0644 rseqc-src/README.md /opt/rseqc/share/doc/rseqc/README.md; \
    install -m 0644 rseqc-src/PKG-INFO /opt/rseqc/share/doc/rseqc/PKG-INFO; \
    cp -R rseqc-src/doc/. /opt/rseqc/share/doc/rseqc/upstream-doc/; \
    install -m 0644 rseqc-src/LICENSE /opt/rseqc/share/licenses/rseqc/LICENSE; \
    python -m pip freeze --all > /opt/rseqc/share/doc/rseqc/requirements.freeze.txt; \
    chown -R root:root /opt/rseqc/share/doc/rseqc /opt/rseqc/share/licenses/rseqc; \
    { \
      echo "name=RSeQC"; \
      echo "version=${RSEQC_VERSION}"; \
      echo "source=${RSEQC_SDIST_URL}"; \
      echo "source_sha256=${RSEQC_SDIST_SHA256}"; \
      echo "homepage=https://rseqc.sourceforge.net/"; \
      echo "pypi=https://pypi.org/project/RSeQC/${RSEQC_VERSION}/"; \
      echo "repository=https://github.com/liguowang/RSeQC"; \
      echo "git_tag=v5.05"; \
      echo "git_tag_commit=0d2e017723c5c4b41eb3b938e1631692d187de1f"; \
    } > /opt/rseqc/share/doc/rseqc/source.txt; \
    test -z "$(find /opt/rseqc -xdev -uid +65535 -print -quit)"; \
    test -z "$(find /opt/rseqc -xdev -gid +65535 -print -quit)"; \
    test "$(python -c 'import importlib.metadata; print(importlib.metadata.version("RSeQC"))')" = "${RSEQC_VERSION}"; \
    bam_stat.py --version 2>&1 | grep -Fx "bam_stat.py ${RSEQC_VERSION}" >/dev/null; \
    bam_stat.py --help 2>&1 | grep -F "Summarize mapping statistics" >/dev/null; \
    infer_experiment.py --help 2>&1 | grep -F "Input alignment file in SAM or BAM format" >/dev/null; \
    geneBody_coverage.py --help 2>&1 | grep -F "Reference gene model in BED12 format" >/dev/null; \
    sc_seqLogo.py --help 2>&1 | grep -F "DNA sequence logo" >/dev/null; \
    sc_seqQual.py --help 2>&1 | grep -F -- "--skip-heatmap" >/dev/null; \
    FPKM-UQ.py --help 2>&1 | grep -F -- "--print-htseq-command" >/dev/null; \
    htseq-count --help 2>&1 | grep -F "htseq-count" >/dev/null; \
    Rscript --version 2>&1 | grep -F "Rscript" >/dev/null; \
    Rscript -e 'stopifnot(requireNamespace("pheatmap", quietly=TRUE))'; \
    awk --version 2>&1 | grep -F "GNU Awk" >/dev/null; \
    python -c 'import qcmodule, pysam, bx, numpy, pyBigWig, logomaker, matplotlib'; \
    export LD_LIBRARY_PATH="/opt/rseqc/venv/lib/python3.11/site-packages/numpy.libs:/opt/rseqc/venv/lib/python3.11/site-packages/pillow.libs${LD_LIBRARY_PATH:+:${LD_LIBRARY_PATH}}"; \
    python -c 'import importlib.util; names=("pysam.libchtslib","bx.intervals.intersection","numpy.core._multiarray_umath","pyBigWig","pandas._libs.algos","PIL._imaging"); [print(importlib.util.find_spec(name).origin) for name in names]' > /tmp/rseqc-native-libs.txt; \
    test "$(wc -l < /tmp/rseqc-native-libs.txt)" -eq 6; \
    : > /tmp/rseqc-ldd.txt; \
    while IFS= read -r lib; do test -s "$lib"; ldd "$lib" >> /tmp/rseqc-ldd.txt; done < /tmp/rseqc-native-libs.txt; \
    grep -F "libc.so" /tmp/rseqc-ldd.txt >/dev/null; \
    if grep -F "not found" /tmp/rseqc-ldd.txt; then exit 1; fi; \
    mkdir -p /tmp/rseqc-check; \
    cd /tmp/rseqc-check; \
    python -c 'import pysam; header={"HD":{"VN":"1.6","SO":"coordinate"},"SQ":[{"SN":"chr1","LN":1000}]}; out=pysam.AlignmentFile("tiny.bam","wb",header=header); a=pysam.AlignedSegment(); a.query_name="r1"; a.query_sequence="ACGT"*12+"AC"; a.flag=0; a.reference_id=0; a.reference_start=100; a.mapping_quality=60; a.cigar=[(0,50)]; a.query_qualities=pysam.qualitystring_to_array("I"*50); out.write(a); out.close(); pysam.index("tiny.bam")'; \
    printf 'chr1\t90\t220\tgene1\t0\t+\t90\t220\t0\t1\t130\t0\n' > genes.bed; \
    bam_stat.py -i tiny.bam > bam_stat.out; \
    grep -F "Total records:" bam_stat.out >/dev/null; \
    grep -F "mapq >= mapq_cut (unique):" bam_stat.out >/dev/null; \
    infer_experiment.py -i tiny.bam -r genes.bed -s 10 > infer.out 2>&1; \
    grep -E "This is SingleEnd Data|Unknown Data type" infer.out >/dev/null; \
    cd /; \
    rm -rf /tmp/rseqc-check /tmp/build /tmp/rseqc-ldd.txt /tmp/rseqc-native-libs.txt; \
    find /opt/rseqc -type d -name __pycache__ -prune -exec rm -rf '{}' +; \
    find /opt/rseqc -type f \( -name '*.pyc' -o -name '*.pyo' \) -delete; \
    test -z "$(find /opt/rseqc -type f \( -name '*.pyc' -o -name '*.pyo' \) -print -quit)"

WORKDIR /root

ENV TAFFISH_ENV=TAFFISH
ENV TAFFISH_NAME=rseqc
