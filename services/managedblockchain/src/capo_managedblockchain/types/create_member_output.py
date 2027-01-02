"""Generated from Smithy shape ``com.amazonaws.managedblockchain#CreateMemberOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.resource_id_string


class CreateMemberOutput(TypedDict, closed=True):
    member_id: NotRequired[
        "capo_managedblockchain.types.resource_id_string.ResourceIdString"
    ]
    """<p>The unique identifier of the member.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateMemberOutput:
    out: CreateMemberOutput = {}  # type: ignore[typeddict-item]
    if data.get("MemberId") is not None:
        out["member_id"] = data["MemberId"]
    return out
