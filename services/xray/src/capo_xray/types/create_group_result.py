"""Generated from Smithy shape ``com.amazonaws.xray#CreateGroupResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.group


class CreateGroupResult(TypedDict, closed=True):
    group: NotRequired["capo_xray.types.group.Group"]
    """<p>The group that was created. Contains the name of the group that was created, the Amazon Resource Name (ARN) of the group that was generated based on the group name, the filter expression, and the insight configuration that was assigned to the group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateGroupResult:
    out: CreateGroupResult = {}  # type: ignore[typeddict-item]
    if data.get("Group") is not None:
        import capo_xray.types.group

        out["group"] = capo_xray.types.group._deserialize_json(data["Group"])
    return out
