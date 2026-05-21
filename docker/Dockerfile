ARG RSEQC_VERSION=5.0.4
ARG RSEQC_SDIST_URL=https://files.pythonhosted.org/packages/f8/04/f32be86c3e14fa77b0dae3a9cdea9e5795642960ade79e3d463664101a4d/rseqc-5.0.4.tar.gz
ARG RSEQC_SDIST_SHA256=b7f3996f3de0b0b0a09eec949281a8f3e665a20827fcb3cbbd7546b94574a088

FROM debian:12-slim

ARG RSEQC_VERSION
ARG RSEQC_SDIST_URL
ARG RSEQC_SDIST_SHA256

ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONNOUSERSITE=1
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
    install -d /opt/rseqc/share/doc/rseqc/upstream-doc /opt/rseqc/share/licenses/rseqc; \
    install -m 0644 rseqc-src/README.md /opt/rseqc/share/doc/rseqc/README.md; \
    install -m 0644 rseqc-src/PKG-INFO /opt/rseqc/share/doc/rseqc/PKG-INFO; \
    cp -R rseqc-src/doc/. /opt/rseqc/share/doc/rseqc/upstream-doc/; \
    install -m 0644 rseqc-src/LICENSE /opt/rseqc/share/licenses/rseqc/LICENSE; \
    chown -R root:root /opt/rseqc/share/doc/rseqc /opt/rseqc/share/licenses/rseqc; \
    { \
      echo "name=RSeQC"; \
      echo "version=${RSEQC_VERSION}"; \
      echo "source=${RSEQC_SDIST_URL}"; \
      echo "source_sha256=${RSEQC_SDIST_SHA256}"; \
      echo "homepage=https://rseqc.sourceforge.net/"; \
      echo "pypi=https://pypi.org/project/RSeQC/${RSEQC_VERSION}/"; \
    } > /opt/rseqc/share/doc/rseqc/source.txt; \
    test -z "$(find /opt/rseqc -xdev -uid +65535 -print -quit)"; \
    test -z "$(find /opt/rseqc -xdev -gid +65535 -print -quit)"; \
    test "$(python -c 'import importlib.metadata; print(importlib.metadata.version("RSeQC"))')" = "${RSEQC_VERSION}"; \
    bam_stat.py --version 2>&1 | grep -Fx "bam_stat.py ${RSEQC_VERSION}" >/dev/null; \
    bam_stat.py --help 2>&1 | grep -F "Summarizing mapping statistics" >/dev/null; \
    infer_experiment.py --help 2>&1 | grep -F "Input alignment file in SAM or BAM format" >/dev/null; \
    geneBody_coverage.py --help 2>&1 | grep -F "Reference gene model in bed format" >/dev/null; \
    sc_seqLogo.py --help 2>&1 | grep -F "DNA sequence logo" >/dev/null; \
    htseq-count --help 2>&1 | grep -F "htseq-count" >/dev/null; \
    Rscript --version 2>&1 | grep -F "Rscript" >/dev/null; \
    awk --version 2>&1 | grep -F "GNU Awk" >/dev/null; \
    python -c 'import qcmodule, pysam, bx, numpy, pyBigWig, logomaker, matplotlib'; \
    export LD_LIBRARY_PATH="/opt/rseqc/venv/lib/python3.11/site-packages/numpy.libs:/opt/rseqc/venv/lib/python3.11/site-packages/pillow.libs${LD_LIBRARY_PATH:+:${LD_LIBRARY_PATH}}"; \
    find /opt/rseqc/venv -type f -name '*.so' -print0 | xargs -0 -r ldd > /tmp/rseqc-ldd.txt; \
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
    read_GC.py -i tiny.bam -o gc > gc.out 2>&1; \
    test -s gc.GC.xls; \
    test -s gc.GC_plot.r; \
    test -s gc.GC_plot.pdf; \
    cd /; \
    rm -rf /tmp/rseqc-check /tmp/build /tmp/rseqc-ldd.txt

WORKDIR /root

ENV TAFFISH_ENV=TAFFISH
ENV TAFFISH_NAME=rseqc
