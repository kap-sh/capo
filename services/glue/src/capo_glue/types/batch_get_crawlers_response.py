"""Generated from Smithy shape ``com.amazonaws.glue#BatchGetCrawlersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.crawler_list
    import capo_glue.types.crawler_name_list


class BatchGetCrawlersResponse(TypedDict, closed=True):
    crawlers: NotRequired["capo_glue.types.crawler_list.CrawlerList"]
    """<p>A list of crawler definitions.</p>"""
    crawlers_not_found: NotRequired["capo_glue.types.crawler_name_list.CrawlerNameList"]
    """<p>A list of names of crawlers that were not found.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchGetCrawlersResponse:
    out: BatchGetCrawlersResponse = {}  # type: ignore[typeddict-item]
    if data.get("Crawlers") is not None:
        import capo_glue.types.crawler_list

        out["crawlers"] = capo_glue.types.crawler_list._deserialize_aws_json_1_1(
            data["Crawlers"]
        )
    if data.get("CrawlersNotFound") is not None:
        import capo_glue.types.crawler_name_list

        out["crawlers_not_found"] = (
            capo_glue.types.crawler_name_list._deserialize_aws_json_1_1(
                data["CrawlersNotFound"]
            )
        )
    return out
