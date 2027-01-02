"""Generated from Smithy shape ``com.amazonaws.glue#GetCrawlersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.crawler_list
    import capo_glue.types.token


class GetCrawlersResponse(TypedDict, closed=True):
    crawlers: NotRequired["capo_glue.types.crawler_list.CrawlerList"]
    """<p>A list of crawler metadata.</p>"""
    next_token: NotRequired["capo_glue.types.token.Token"]
    """<p>A continuation token, if the returned list has not reached the end of those defined in this customer account.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetCrawlersResponse:
    out: GetCrawlersResponse = {}  # type: ignore[typeddict-item]
    if data.get("Crawlers") is not None:
        import capo_glue.types.crawler_list

        out["crawlers"] = capo_glue.types.crawler_list._deserialize_aws_json_1_1(
            data["Crawlers"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
