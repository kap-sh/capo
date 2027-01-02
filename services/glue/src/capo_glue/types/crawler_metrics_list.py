"""Generated from Smithy shape ``com.amazonaws.glue#CrawlerMetricsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.crawler_metrics

CrawlerMetricsList: TypeAlias = list["capo_glue.types.crawler_metrics.CrawlerMetrics"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CrawlerMetricsList:
    import capo_glue.types.crawler_metrics

    out: CrawlerMetricsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.crawler_metrics._deserialize_aws_json_1_1(item))
    return out
