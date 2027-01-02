"""Generated from Smithy shape ``com.amazonaws.servicequotas#ServiceInfoListDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_quotas.types.service_info

ServiceInfoListDefinition: TypeAlias = list[
    "capo_service_quotas.types.service_info.ServiceInfo"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ServiceInfoListDefinition:
    import capo_service_quotas.types.service_info

    out: ServiceInfoListDefinition = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_quotas.types.service_info._deserialize_aws_json_1_1(item)
        )
    return out
