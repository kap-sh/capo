"""Generated from Smithy shape ``com.amazonaws.rtbfabric#UpdateType``."""

from typing import Literal, TypeAlias, cast

UpdateType: TypeAlias = Literal[
    "GATEWAY_CONFIG_UPDATE",
    "LINK_CONFIG_UPDATE",
    "LINK_FLOW_UPDATE",
    "ROUTING_RULE_UPDATE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateType) -> str:
    return value


def _deserialize_json(data: str) -> UpdateType:
    return cast(UpdateType, data)
