"""Generated from Smithy shape ``com.amazonaws.servicequotas#ExclusionQuotaList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_quotas.types.excluded_service
    import capo_service_quotas.types.quota_info_list

ExclusionQuotaList: TypeAlias = dict[
    "capo_service_quotas.types.excluded_service.ExcludedService",
    "capo_service_quotas.types.quota_info_list.QuotaInfoList",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ExclusionQuotaList:
    out: ExclusionQuotaList = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_service_quotas.types.quota_info_list

        out[key] = capo_service_quotas.types.quota_info_list._deserialize_aws_json_1_1(
            value
        )
    return out
