"""Generated from Smithy shape ``com.amazonaws.deadline#AssignedSessionAction``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.assigned_session_action_definition
    import capo_deadline.types.session_action_id


class AssignedSessionAction(TypedDict, closed=True):
    session_action_id: "capo_deadline.types.session_action_id.SessionActionId"
    """The session action ID for the assigned session."""
    definition: "capo_deadline.types.assigned_session_action_definition.AssignedSessionActionDefinition"
    """The definition of the assigned session action."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssignedSessionAction:
    out: AssignedSessionAction = {}  # type: ignore[typeddict-item]
    if data.get("sessionActionId") is not None:
        out["session_action_id"] = data["sessionActionId"]
    else:
        out["session_action_id"] = ""
    if data.get("definition") is not None:
        import capo_deadline.types.assigned_session_action_definition

        out["definition"] = (
            capo_deadline.types.assigned_session_action_definition._deserialize_json(
                data["definition"]
            )
        )
    else:
        out["definition"] = {"$unknown": {"name": ""}}
    return out


def _redact_sensitive(value: AssignedSessionAction) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "definition" in value:
        import capo_deadline.types.assigned_session_action_definition

        out["definition"] = (
            capo_deadline.types.assigned_session_action_definition._redact_sensitive(
                value["definition"]
            )
        )
    return out
