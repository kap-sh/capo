"""Generated from Smithy shape ``com.amazonaws.glue#ListCrawlersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.crawler_name_list
    import capo_glue.types.token


class ListCrawlersResponse(TypedDict, closed=True):
    crawler_names: NotRequired["capo_glue.types.crawler_name_list.CrawlerNameList"]
    """<p>The names of all crawlers in the account, or the crawlers with the specified tags.</p>"""
    next_token: NotRequired["capo_glue.types.token.Token"]
    """<p>A continuation token, if the returned list does not contain the last metric available.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListCrawlersResponse:
    out: ListCrawlersResponse = {}  # type: ignore[typeddict-item]
    if data.get("CrawlerNames") is not None:
        import capo_glue.types.crawler_name_list

        out["crawler_names"] = (
            capo_glue.types.crawler_name_list._deserialize_aws_json_1_1(
                data["CrawlerNames"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
