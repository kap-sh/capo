"""Generated from Smithy shape ``com.amazonaws.amplifygen3#WafConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.waf_config

WafConfigList: TypeAlias = list["capo_amplifygen3.types.waf_config.WafConfig"]


# --- restJson1 ser/de ---
def serialize_json(value: WafConfigList) -> list:
    import capo_amplifygen3.types.waf_config

    out: list = []
    for item in value:
        out.append(capo_amplifygen3.types.waf_config.serialize_json(item))
    return out


def deserialize_json(data: list) -> WafConfigList:
    import capo_amplifygen3.types.waf_config

    out: WafConfigList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.waf_config.deserialize_json(item))
    return out
