"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#FlowControlNodeType``."""

from typing import Literal, TypeAlias, cast

FlowControlNodeType: TypeAlias = Literal[
    "Iterator",
    "Loop",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> FlowControlNodeType:
    return cast(FlowControlNodeType, data)
