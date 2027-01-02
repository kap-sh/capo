"""Generated from Smithy shape ``com.amazonaws.glue#ListCrawlsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.crawler_history_list
    import capo_glue.types.token


class ListCrawlsResponse(TypedDict, closed=True):
    crawls: NotRequired["capo_glue.types.crawler_history_list.CrawlerHistoryList"]
    """<p>A list of <code>CrawlerHistory</code> objects representing the crawl runs that meet your criteria.</p>"""
    next_token: NotRequired["capo_glue.types.token.Token"]
    """<p>A continuation token for paginating the returned list of tokens, returned if the current segment of the list is not the last.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListCrawlsResponse:
    out: ListCrawlsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Crawls") is not None:
        import capo_glue.types.crawler_history_list

        out["crawls"] = capo_glue.types.crawler_history_list._deserialize_aws_json_1_1(
            data["Crawls"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
