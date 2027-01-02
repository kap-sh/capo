"""Generated from Smithy shape ``com.amazonaws.glue#CrawlerNodeDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.crawl_list


class CrawlerNodeDetails(TypedDict, closed=True):
    crawls: NotRequired["capo_glue.types.crawl_list.CrawlList"]
    """<p>A list of crawls represented by the crawl node.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CrawlerNodeDetails:
    out: CrawlerNodeDetails = {}  # type: ignore[typeddict-item]
    if data.get("Crawls") is not None:
        import capo_glue.types.crawl_list

        out["crawls"] = capo_glue.types.crawl_list._deserialize_aws_json_1_1(
            data["Crawls"]
        )
    return out
