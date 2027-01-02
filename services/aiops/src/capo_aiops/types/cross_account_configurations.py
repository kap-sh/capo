"""Generated from Smithy shape ``com.amazonaws.aiops#CrossAccountConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_aiops.types.cross_account_configuration

CrossAccountConfigurations: TypeAlias = list[
    "capo_aiops.types.cross_account_configuration.CrossAccountConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CrossAccountConfigurations) -> list:
    import capo_aiops.types.cross_account_configuration

    out: list = []
    for item in value:
        out.append(capo_aiops.types.cross_account_configuration._serialize_json(item))
    return out


def _deserialize_json(data: list) -> CrossAccountConfigurations:
    import capo_aiops.types.cross_account_configuration

    out: CrossAccountConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(capo_aiops.types.cross_account_configuration._deserialize_json(item))
    return out
