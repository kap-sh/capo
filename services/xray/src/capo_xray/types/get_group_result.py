"""Generated from Smithy shape ``com.amazonaws.xray#GetGroupResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.group


class GetGroupResult(TypedDict, closed=True):
    group: NotRequired["capo_xray.types.group.Group"]
    """<p>The group that was requested. Contains the name of the group, the ARN of the group, the filter expression, and the insight configuration assigned to the group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetGroupResult:
    out: GetGroupResult = {}  # type: ignore[typeddict-item]
    if data.get("Group") is not None:
        import capo_xray.types.group

        out["group"] = capo_xray.types.group._deserialize_json(data["Group"])
    return out
