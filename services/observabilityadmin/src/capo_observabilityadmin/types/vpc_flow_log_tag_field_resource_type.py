"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#VPCFlowLogTagFieldResourceType``."""

from typing import Literal, TypeAlias, cast

"""<p> Specifies the resource types whose tags can be included in flow log records. Valid values are <code>network-interface</code>, <code>instance</code>, and <code>auto-scaling-group</code>. </p>"""
VPCFlowLogTagFieldResourceType: TypeAlias = Literal[
    "network-interface",
    "instance",
    "auto-scaling-group",
]


# --- restJson1 ser/de ---
def _serialize_json(value: VPCFlowLogTagFieldResourceType) -> str:
    return value


def _deserialize_json(data: str) -> VPCFlowLogTagFieldResourceType:
    return cast(VPCFlowLogTagFieldResourceType, data)
