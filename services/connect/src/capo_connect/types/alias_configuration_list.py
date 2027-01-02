"""Generated from Smithy shape ``com.amazonaws.connect#AliasConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.alias_configuration

AliasConfigurationList: TypeAlias = list[
    "capo_connect.types.alias_configuration.AliasConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AliasConfigurationList:
    import capo_connect.types.alias_configuration

    out: AliasConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.alias_configuration._deserialize_json(item))
    return out
