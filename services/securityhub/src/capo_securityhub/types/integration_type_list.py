"""Generated from Smithy shape ``com.amazonaws.securityhub#IntegrationTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.integration_type

IntegrationTypeList: TypeAlias = list[
    "capo_securityhub.types.integration_type.IntegrationType"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IntegrationTypeList:
    import capo_securityhub.types.integration_type

    out: IntegrationTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.integration_type._deserialize_json(item))
    return out
