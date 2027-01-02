"""Generated from Smithy shape ``com.amazonaws.servicequotas#RequestedServiceQuotaChangeHistoryListDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_quotas.types.requested_service_quota_change

RequestedServiceQuotaChangeHistoryListDefinition: TypeAlias = list[
    "capo_service_quotas.types.requested_service_quota_change.RequestedServiceQuotaChange"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: list,
) -> RequestedServiceQuotaChangeHistoryListDefinition:
    import capo_service_quotas.types.requested_service_quota_change

    out: RequestedServiceQuotaChangeHistoryListDefinition = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_quotas.types.requested_service_quota_change._deserialize_aws_json_1_1(
                item
            )
        )
    return out
