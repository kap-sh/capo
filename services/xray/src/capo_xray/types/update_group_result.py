"""Generated from Smithy shape ``com.amazonaws.xray#UpdateGroupResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.group


class UpdateGroupResult(TypedDict, closed=True):
    group: NotRequired["capo_xray.types.group.Group"]
    """<p>The group that was updated. Contains the name of the group that was updated, the ARN of the group that was updated, the updated filter expression, and the updated insight configuration assigned to the group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateGroupResult:
    out: UpdateGroupResult = {}  # type: ignore[typeddict-item]
    if data.get("Group") is not None:
        import capo_xray.types.group

        out["group"] = capo_xray.types.group._deserialize_json(data["Group"])
    return out
