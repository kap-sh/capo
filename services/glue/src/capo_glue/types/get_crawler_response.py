"""Generated from Smithy shape ``com.amazonaws.glue#GetCrawlerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.crawler


class GetCrawlerResponse(TypedDict, closed=True):
    crawler: NotRequired["capo_glue.types.crawler.Crawler"]
    """<p>The metadata for the specified crawler.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetCrawlerResponse:
    out: GetCrawlerResponse = {}  # type: ignore[typeddict-item]
    if data.get("Crawler") is not None:
        import capo_glue.types.crawler

        out["crawler"] = capo_glue.types.crawler._deserialize_aws_json_1_1(
            data["Crawler"]
        )
    return out
