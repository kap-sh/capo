"""Generated from Smithy shape ``com.amazonaws.glue#CrawlsFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.crawls_filter

CrawlsFilterList: TypeAlias = list["capo_glue.types.crawls_filter.CrawlsFilter"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CrawlsFilterList) -> list:
    import capo_glue.types.crawls_filter

    out: list = []
    for item in value:
        out.append(capo_glue.types.crawls_filter._serialize_aws_json_1_1(item))
    return out
