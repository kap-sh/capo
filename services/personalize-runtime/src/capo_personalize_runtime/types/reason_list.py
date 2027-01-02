"""Generated from Smithy shape ``com.amazonaws.personalizeruntime#ReasonList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_personalize_runtime.types.reason

ReasonList: TypeAlias = list["capo_personalize_runtime.types.reason.Reason"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReasonList:
    return [item for item in data if item is not None]
