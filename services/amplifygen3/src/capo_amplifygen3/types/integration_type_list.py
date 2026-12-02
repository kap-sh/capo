"""Generated from Smithy shape ``com.amazonaws.amplifygen3#IntegrationTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.integration_type

IntegrationTypeList: TypeAlias = list[
    "capo_amplifygen3.types.integration_type.IntegrationType"
]


# --- restJson1 ser/de ---
def serialize_json(value: IntegrationTypeList) -> list:
    import capo_amplifygen3.types.integration_type

    out: list = []
    for item in value:
        out.append(capo_amplifygen3.types.integration_type.serialize_json(item))
    return out


def deserialize_json(data: list) -> IntegrationTypeList:
    import capo_amplifygen3.types.integration_type

    out: IntegrationTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.integration_type.deserialize_json(item))
    return out
