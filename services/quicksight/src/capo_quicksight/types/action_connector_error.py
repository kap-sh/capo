"""Generated from Smithy shape ``com.amazonaws.quicksight#ActionConnectorError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.action_connector_error_type


class ActionConnectorError(TypedDict, closed=True):
    message: NotRequired["str"]
    """<p>The error message describing what went wrong with the action connector.</p>"""
    type: NotRequired[
        "capo_quicksight.types.action_connector_error_type.ActionConnectorErrorType"
    ]
    """<p>The type or category of the error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ActionConnectorError:
    out: ActionConnectorError = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("Type") is not None:
        import capo_quicksight.types.action_connector_error_type

        out["type"] = (
            capo_quicksight.types.action_connector_error_type._deserialize_json(
                data["Type"]
            )
        )
    return out
