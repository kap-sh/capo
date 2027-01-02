"""Generated from Smithy shape ``com.amazonaws.servicequotas#QuotaInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_quotas.types.quota_info

QuotaInfoList: TypeAlias = list["capo_service_quotas.types.quota_info.QuotaInfo"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> QuotaInfoList:
    import capo_service_quotas.types.quota_info

    out: QuotaInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_service_quotas.types.quota_info._deserialize_aws_json_1_1(item))
    return out
