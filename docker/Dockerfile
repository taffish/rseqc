# The multi-platform digest fixes base bytes, not future registry retention.
# Debian apt repositories still roll forward. Review official replacements and
# rebuild both platforms on failures; inventories are receipts, not apt locks.
FROM debian:12-slim@sha256:7c7b2c966bc9ee8cedfeef67e0e279108992c77681fa595db4a9d65c06ccc587

ARG RSEQC_VERSION=5.0.6
# The official archive is hash-pinned, not guaranteed to remain hosted forever.
# Recover identical verified bytes on a 404, or review a successor and revalidate.
ARG RSEQC_SDIST_URL=https://files.pythonhosted.org/packages/b3/5d/d2b5a081b28763337630029823c377b94105ea7ff50d39448082d3c253ef/rseqc-5.0.6.tar.gz
ARG RSEQC_SDIST_SHA256=b361a45ef4a9bb90e926d19abc7801b840897ccad4627f41750972d8cf18cad7
ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 MPLBACKEND=Agg \
    TAFFISH_ENV=TAFFISH TAFFISH_NAME=rseqc

RUN set -eux; \
    apt-get -o Acquire::Retries=3 update; \
    apt-get -o Acquire::Retries=3 install -y --no-install-recommends \
      bash bzip2 ca-certificates curl file fontconfig fonts-dejavu-core \
      gawk gzip libc-bin libgfortran5 python3 python3-htseq python3-pip \
      python3-pybigwig python3-venv r-base-core r-cran-pheatmap tar xz-utils; \
    rm -rf /var/lib/apt/lists/* /var/cache/apt/archives/*.deb; \
    python3 -m venv --system-site-packages /opt/rseqc/venv

ENV PATH=/opt/rseqc/bin:/opt/rseqc/venv/bin:${PATH}
WORKDIR /tmp/build
COPY docker/fix-heatmap.py /tmp/fix-heatmap.py

# Transitive PyPI dependencies are resolved at build time and may drift.
# Retain pip freeze/dpkg receipts; resolver or ABI changes require full validation.
# numpy stays on 1.x to match Debian's HTSeq and pyBigWig extension ABI.
RUN set -eux; \
    python -m pip install --no-cache-dir "pip==26.1.1" "setuptools==82.0.1" \
      "wheel==0.47.0" "numpy<2"; \
    curl -fL --retry 3 --connect-timeout 30 --max-time 300 \
      "${RSEQC_SDIST_URL}" -o rseqc.tar.gz; \
    echo "${RSEQC_SDIST_SHA256}  rseqc.tar.gz" | sha256sum -c -; \
    mkdir rseqc-src; \
    tar --no-same-owner -xzf rseqc.tar.gz -C rseqc-src --strip-components=1; \
    install -d /opt/rseqc/share/doc/rseqc/upstream-doc \
      /opt/rseqc/share/licenses/rseqc /opt/rseqc/share/patches /opt/rseqc/share/sources; \
    install -m 0644 rseqc.tar.gz /opt/rseqc/share/sources/rseqc-5.0.6.tar.gz; \
    python /tmp/fix-heatmap.py rseqc-src > /opt/rseqc/share/doc/rseqc/heatmap-patch.txt; \
    install -m 0644 /tmp/fix-heatmap.py /opt/rseqc/share/patches/fix-heatmap.py; \
    python -m pip install --no-cache-dir --only-binary=:all: --no-build-isolation "numpy<2" ./rseqc-src; \
    python -m pip check; \
    install -m 0644 rseqc-src/README.md rseqc-src/PKG-INFO rseqc-src/CITATION.cff /opt/rseqc/share/doc/rseqc/; \
    cp -R rseqc-src/doc/. /opt/rseqc/share/doc/rseqc/upstream-doc/; \
    install -m 0644 rseqc-src/LICENSE /opt/rseqc/share/licenses/rseqc/LICENSE; \
    python -m pip freeze --all > /opt/rseqc/share/doc/rseqc/requirements.freeze.txt; \
    dpkg-query -W > /opt/rseqc/share/doc/rseqc/dpkg.tsv; \
    { \
      echo "name=RSeQC"; echo "version=${RSEQC_VERSION}"; \
      echo "source=${RSEQC_SDIST_URL}"; echo "source_sha256=${RSEQC_SDIST_SHA256}"; \
      echo "git_tag=v5.0.6"; echo "git_tag_commit=da6e8687f64373fea75fc8a8f79adec9e202acc2"; \
    } > /opt/rseqc/share/doc/rseqc/source.txt; \
    chown -R root:root /opt/rseqc/share; \
    rm -rf /tmp/build /tmp/fix-heatmap.py /root/.cache; \
    find /opt/rseqc/venv -type d -name __pycache__ -prune -exec rm -rf '{}' +; \
    rm -rf /opt/rseqc/venv/lib/python3.11/site-packages/numpy/core/include \
      /opt/rseqc/venv/lib/python3.11/site-packages/numpy/_core/include

COPY docker/rseqc-resources docker/rseqc-smoke src/resource_validation.py /opt/rseqc/bin/
COPY docker/resources.json /opt/rseqc/share/resources.json
COPY tests/test-resources.py /opt/rseqc/share/tests/test-resources.py
RUN set -eux; \
    chmod 0755 /opt/rseqc/bin/rseqc-resources /opt/rseqc/bin/rseqc-smoke; \
    chmod 0644 /opt/rseqc/bin/resource_validation.py /opt/rseqc/share/resources.json; \
    test -z "$(find /opt/rseqc -xdev -uid +65535 -print -quit)"; \
    test -z "$(find /opt/rseqc -xdev -gid +65535 -print -quit)"; \
    rseqc-smoke buildtime

# No rendering in build-time checks. PNG/PDF, resource transactions and all
# backend-specific write paths are exercised by independent runtime smoke.
WORKDIR /tmp
