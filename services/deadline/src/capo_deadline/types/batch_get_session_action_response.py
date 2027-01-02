"""Generated from Smithy shape ``com.amazonaws.deadline#BatchGetSessionActionResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.batch_get_session_action_errors
    import capo_deadline.types.batch_get_session_action_items


class BatchGetSessionActionResponse(TypedDict, closed=True):
    session_actions: (
        "capo_deadline.types.batch_get_session_action_items.BatchGetSessionActionItems"
    )
    """A list of session actions that were successfully retrieved."""
    errors: "capo_deadline.types.batch_get_session_action_errors.BatchGetSessionActionErrors"
    """A list of errors for session actions that could not be retrieved."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetSessionActionResponse:
    out: BatchGetSessionActionResponse = {}  # type: ignore[typeddict-item]
    if data.get("sessionActions") is not None:
        import capo_deadline.types.batch_get_session_action_items

        out["session_actions"] = (
            capo_deadline.types.batch_get_session_action_items._deserialize_json(
                data["sessionActions"]
            )
        )
    else:
        out["session_actions"] = []
    if data.get("errors") is not None:
        import capo_deadline.types.batch_get_session_action_errors

        out["errors"] = (
            capo_deadline.types.batch_get_session_action_errors._deserialize_json(
                data["errors"]
            )
        )
    else:
        out["errors"] = []
    return out


def _redact_sensitive(value: BatchGetSessionActionResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "session_actions" in value:
        import capo_deadline.types.batch_get_session_action_items

        out["session_actions"] = (
            capo_deadline.types.batch_get_session_action_items._redact_sensitive(
                value["session_actions"]
            )
        )
    return out
