"""Generated from Smithy shape ``com.amazonaws.connectparticipant#ViewActions``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_connectparticipant.types.view_action

ViewActions: TypeAlias = list["capo_connectparticipant.types.view_action.ViewAction"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ViewActions:
    return [item for item in data if item is not None]


def redact_sensitive(value: ViewActions) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
