"""Generated from Smithy shape ``com.amazonaws.guardduty#ContentPolicyFilterAction``."""

from typing import Literal, TypeAlias, cast

ContentPolicyFilterAction: TypeAlias = Literal[
    "BLOCKED",
    "NONE",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> ContentPolicyFilterAction:
    return cast(ContentPolicyFilterAction, data)
