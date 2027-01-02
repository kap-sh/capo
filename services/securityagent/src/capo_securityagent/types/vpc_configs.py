"""Generated from Smithy shape ``com.amazonaws.securityagent#VpcConfigs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.vpc_config

VpcConfigs: TypeAlias = list["capo_securityagent.types.vpc_config.VpcConfig"]


# --- restJson1 ser/de ---
def _serialize_json(value: VpcConfigs) -> list:
    import capo_securityagent.types.vpc_config

    out: list = []
    for item in value:
        out.append(capo_securityagent.types.vpc_config._serialize_json(item))
    return out


def _deserialize_json(data: list) -> VpcConfigs:
    import capo_securityagent.types.vpc_config

    out: VpcConfigs = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityagent.types.vpc_config._deserialize_json(item))
    return out
