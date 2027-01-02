"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#ComponentEvent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.action_parameters


class ComponentEvent(TypedDict, closed=True):
    action: NotRequired["str"]
    """<p>The action to perform when a specific event is raised.</p>"""
    parameters: NotRequired[
        "capo_amplifyuibuilder.types.action_parameters.ActionParameters"
    ]
    """<p>Describes information about the action.</p>"""
    binding_event: NotRequired["str"]
    """<p>Binds an event to an action on a component. When you specify a <code>bindingEvent</code>, the event is called when the action is performed.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ComponentEvent) -> dict:
    out: dict = {}
    if "action" in value:
        out["action"] = value["action"]
    if "parameters" in value:
        import capo_amplifyuibuilder.types.action_parameters

        out["parameters"] = (
            capo_amplifyuibuilder.types.action_parameters._serialize_json(
                value["parameters"]
            )
        )
    if "binding_event" in value:
        out["bindingEvent"] = value["binding_event"]
    return out


def _deserialize_json(data: dict) -> ComponentEvent:
    out: ComponentEvent = {}  # type: ignore[typeddict-item]
    if data.get("action") is not None:
        out["action"] = data["action"]
    if data.get("parameters") is not None:
        import capo_amplifyuibuilder.types.action_parameters

        out["parameters"] = (
            capo_amplifyuibuilder.types.action_parameters._deserialize_json(
                data["parameters"]
            )
        )
    if data.get("bindingEvent") is not None:
        out["binding_event"] = data["bindingEvent"]
    return out
