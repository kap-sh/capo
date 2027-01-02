"""Generated from Smithy shape ``com.amazonaws.storagegateway#CancelCacheReportOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.cache_report_arn


class CancelCacheReportOutput(TypedDict, closed=True):
    cache_report_arn: NotRequired[
        "capo_storage_gateway.types.cache_report_arn.CacheReportARN"
    ]
    """<p>The Amazon Resource Name (ARN) of the cache report you want to cancel.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CancelCacheReportOutput:
    out: CancelCacheReportOutput = {}  # type: ignore[typeddict-item]
    if data.get("CacheReportARN") is not None:
        out["cache_report_arn"] = data["CacheReportARN"]
    return out
