FROM semtech/mu-python-template:2.0.0-beta.4
LABEL maintainer="loketlokaalbestuur@vlaanderen.be"


ENV DOCLING_ARTIFACTS_PATH=/opt/docling/models


RUN mkdir -p "$DOCLING_ARTIFACTS_PATH" \
    && docling-tools models download layout tableformer \
        --output-dir "$DOCLING_ARTIFACTS_PATH" \
    && rm -rf /root/.cache