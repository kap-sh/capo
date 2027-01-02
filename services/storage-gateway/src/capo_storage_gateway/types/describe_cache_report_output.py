"""Generated from Smithy shape ``com.amazonaws.storagegateway#DescribeCacheReportOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.cache_report_info


class DescribeCacheReportOutput(TypedDict, closed=True):
    cache_report_info: NotRequired[
        "capo_storage_gateway.types.cache_report_info.CacheReportInfo"
    ]
    """<p>Contains all informational fields associated with a cache report. Includes name, ARN, tags, status, progress, filters, start time, and end time.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeCacheReportOutput:
    out: DescribeCacheReportOutput = {}  # type: ignore[typeddict-item]
    if data.get("CacheReportInfo") is not None:
        import capo_storage_gateway.types.cache_report_info

        out["cache_report_info"] = (
            capo_storage_gateway.types.cache_report_info._deserialize_aws_json_1_1(
                data["CacheReportInfo"]
            )
        )
    return out
