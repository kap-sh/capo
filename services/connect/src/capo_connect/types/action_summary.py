"""Generated from Smithy shape ``com.amazonaws.connect#ActionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.action_type


class ActionSummary(TypedDict, closed=True):
    action_type: "capo_connect.types.action_type.ActionType"
    """<p>The action type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ActionSummary:
    out: ActionSummary = {}  # type: ignore[typeddict-item]
    if data.get("ActionType") is not None:
        import capo_connect.types.action_type

        out["action_type"] = capo_connect.types.action_type._deserialize_json(
            data["ActionType"]
        )
    else:
        import typing

        out["action_type"] = typing.cast(
            "capo_connect.types.action_type.ActionType", ""
        )
    return out
