"""Generated from Smithy shape ``com.amazonaws.servicequotas#QuotaUtilizationInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_quotas.types.quota_utilization_info

QuotaUtilizationInfoList: TypeAlias = list[
    "capo_service_quotas.types.quota_utilization_info.QuotaUtilizationInfo"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> QuotaUtilizationInfoList:
    import capo_service_quotas.types.quota_utilization_info

    out: QuotaUtilizationInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_quotas.types.quota_utilization_info._deserialize_aws_json_1_1(
                item
            )
        )
    return out
