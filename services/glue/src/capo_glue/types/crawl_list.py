"""Generated from Smithy shape ``com.amazonaws.glue#CrawlList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.crawl

CrawlList: TypeAlias = list["capo_glue.types.crawl.Crawl"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CrawlList:
    import capo_glue.types.crawl

    out: CrawlList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.crawl._deserialize_aws_json_1_1(item))
    return out
