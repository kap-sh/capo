"""Generated from Smithy shape ``com.amazonaws.securityhub#IntegrationV2TypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.integration_v2_type

IntegrationV2TypeList: TypeAlias = list[
    "capo_securityhub.types.integration_v2_type.IntegrationV2Type"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IntegrationV2TypeList:
    import capo_securityhub.types.integration_v2_type

    out: IntegrationV2TypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.integration_v2_type._deserialize_json(item))
    return out
