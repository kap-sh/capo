"""Generated from Smithy shape ``com.amazonaws.configservice#ServicePrincipalValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.service_principal_value

ServicePrincipalValueList: TypeAlias = list[
    "capo_config_service.types.service_principal_value.ServicePrincipalValue"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ServicePrincipalValueList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ServicePrincipalValueList:
    return [item for item in data if item is not None]
