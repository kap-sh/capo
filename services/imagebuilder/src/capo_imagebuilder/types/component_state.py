"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ComponentState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.component_status
    import capo_imagebuilder.types.non_empty_string


class ComponentState(TypedDict, closed=True):
    status: NotRequired["capo_imagebuilder.types.component_status.ComponentStatus"]
    """<p>The current state of the component. Components with a status of <code>DEPRECATED</code> or <code>DISABLED</code> can't be added to new recipes.</p>"""
    reason: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>Describes how or why the component changed state.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ComponentState:
    out: ComponentState = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_imagebuilder.types.component_status

        out["status"] = capo_imagebuilder.types.component_status._deserialize_json(
            data["status"]
        )
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    return out
