"""Generated from Smithy shape ``com.amazonaws.route53recoverycontrolconfig#CreateRoutingControlResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_control_config.types.routing_control


class CreateRoutingControlResponse(TypedDict, closed=True):
    routing_control: NotRequired[
        "capo_route53_recovery_control_config.types.routing_control.RoutingControl"
    ]
    """<p>The routing control that is created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateRoutingControlResponse:
    out: CreateRoutingControlResponse = {}  # type: ignore[typeddict-item]
    if data.get("RoutingControl") is not None:
        import capo_route53_recovery_control_config.types.routing_control

        out["routing_control"] = (
            capo_route53_recovery_control_config.types.routing_control._deserialize_json(
                data["RoutingControl"]
            )
        )
    return out
