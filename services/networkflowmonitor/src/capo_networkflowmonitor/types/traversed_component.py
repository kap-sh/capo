"""Generated from Smithy shape ``com.amazonaws.networkflowmonitor#TraversedComponent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkflowmonitor.types.arn
    import capo_networkflowmonitor.types.component
    import capo_networkflowmonitor.types.component_type


class TraversedComponent(TypedDict, closed=True):
    component_id: NotRequired["capo_networkflowmonitor.types.component.Component"]
    """<p>The identifier for the traversed component.</p>"""
    component_type: NotRequired[
        "capo_networkflowmonitor.types.component_type.ComponentType"
    ]
    """<p>The type of component that was traversed.</p>"""
    component_arn: NotRequired["capo_networkflowmonitor.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of a traversed component.</p>"""
    service_name: NotRequired["str"]
    """<p>The service name for the traversed component.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TraversedComponent:
    out: TraversedComponent = {}  # type: ignore[typeddict-item]
    if data.get("componentId") is not None:
        out["component_id"] = data["componentId"]
    if data.get("componentType") is not None:
        out["component_type"] = data["componentType"]
    if data.get("componentArn") is not None:
        out["component_arn"] = data["componentArn"]
    if data.get("serviceName") is not None:
        out["service_name"] = data["serviceName"]
    return out
