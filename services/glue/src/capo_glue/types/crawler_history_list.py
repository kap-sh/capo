"""Generated from Smithy shape ``com.amazonaws.glue#CrawlerHistoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.crawler_history

CrawlerHistoryList: TypeAlias = list["capo_glue.types.crawler_history.CrawlerHistory"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CrawlerHistoryList:
    import capo_glue.types.crawler_history

    out: CrawlerHistoryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.crawler_history._deserialize_aws_json_1_1(item))
    return out
