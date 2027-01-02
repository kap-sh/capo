"""Generated from Smithy shape ``com.amazonaws.storagegateway#CacheReportList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_storage_gateway.types.cache_report_info

CacheReportList: TypeAlias = list[
    "capo_storage_gateway.types.cache_report_info.CacheReportInfo"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CacheReportList:
    import capo_storage_gateway.types.cache_report_info

    out: CacheReportList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_storage_gateway.types.cache_report_info._deserialize_aws_json_1_1(item)
        )
    return out
