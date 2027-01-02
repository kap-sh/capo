"""Generated from Smithy shape ``com.amazonaws.glue#GetCrawlerMetricsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.crawler_metrics_list
    import capo_glue.types.token


class GetCrawlerMetricsResponse(TypedDict, closed=True):
    crawler_metrics_list: NotRequired[
        "capo_glue.types.crawler_metrics_list.CrawlerMetricsList"
    ]
    """<p>A list of metrics for the specified crawler.</p>"""
    next_token: NotRequired["capo_glue.types.token.Token"]
    """<p>A continuation token, if the returned list does not contain the last metric available.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetCrawlerMetricsResponse:
    out: GetCrawlerMetricsResponse = {}  # type: ignore[typeddict-item]
    if data.get("CrawlerMetricsList") is not None:
        import capo_glue.types.crawler_metrics_list

        out["crawler_metrics_list"] = (
            capo_glue.types.crawler_metrics_list._deserialize_aws_json_1_1(
                data["CrawlerMetricsList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
