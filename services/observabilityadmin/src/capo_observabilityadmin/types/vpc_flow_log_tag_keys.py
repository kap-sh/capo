"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#VPCFlowLogTagKeys``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_observabilityadmin.types.vpc_flow_log_tag_key

VPCFlowLogTagKeys: TypeAlias = list[
    "capo_observabilityadmin.types.vpc_flow_log_tag_key.VPCFlowLogTagKey"
]


# --- restJson1 ser/de ---
def _serialize_json(value: VPCFlowLogTagKeys) -> list:
    return list(value)


def _deserialize_json(data: list) -> VPCFlowLogTagKeys:
    return [item for item in data if item is not None]
