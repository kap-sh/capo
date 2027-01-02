"""Generated from Smithy shape ``com.amazonaws.wellarchitected#CreateLensShareOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.share_id


class CreateLensShareOutput(TypedDict, closed=True):
    share_id: NotRequired["capo_wellarchitected.types.share_id.ShareId"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateLensShareOutput:
    out: CreateLensShareOutput = {}  # type: ignore[typeddict-item]
    if data.get("ShareId") is not None:
        out["share_id"] = data["ShareId"]
    return out
