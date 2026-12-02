"""Generated from Smithy shape ``com.amazonaws.amplifygen3#WafLogConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.waf_log_config

WafLogConfigList: TypeAlias = list["capo_amplifygen3.types.waf_log_config.WafLogConfig"]


# --- restJson1 ser/de ---
def serialize_json(value: WafLogConfigList) -> list:
    import capo_amplifygen3.types.waf_log_config

    out: list = []
    for item in value:
        out.append(capo_amplifygen3.types.waf_log_config.serialize_json(item))
    return out


def deserialize_json(data: list) -> WafLogConfigList:
    import capo_amplifygen3.types.waf_log_config

    out: WafLogConfigList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.waf_log_config.deserialize_json(item))
    return out
