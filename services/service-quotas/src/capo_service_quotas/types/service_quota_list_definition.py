"""Generated from Smithy shape ``com.amazonaws.servicequotas#ServiceQuotaListDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_quotas.types.service_quota

ServiceQuotaListDefinition: TypeAlias = list[
    "capo_service_quotas.types.service_quota.ServiceQuota"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ServiceQuotaListDefinition:
    import capo_service_quotas.types.service_quota

    out: ServiceQuotaListDefinition = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_quotas.types.service_quota._deserialize_aws_json_1_1(item)
        )
    return out
