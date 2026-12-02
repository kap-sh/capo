"""Generated from Smithy shape ``com.amazonaws.amplifygen3#WafLogConfigRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.waf_log_config_request

WafLogConfigRequestList: TypeAlias = list[
    "capo_amplifygen3.types.waf_log_config_request.WafLogConfigRequest"
]


# --- restJson1 ser/de ---
def serialize_json(value: WafLogConfigRequestList) -> list:
    import capo_amplifygen3.types.waf_log_config_request

    out: list = []
    for item in value:
        out.append(capo_amplifygen3.types.waf_log_config_request.serialize_json(item))
    return out


def deserialize_json(data: list) -> WafLogConfigRequestList:
    import capo_amplifygen3.types.waf_log_config_request

    out: WafLogConfigRequestList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.waf_log_config_request.deserialize_json(item))
    return out
