"""Generated from Smithy shape ``com.amazonaws.route53recoverycontrolconfig#DescribeRoutingControlResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_control_config.types.routing_control


class DescribeRoutingControlResponse(TypedDict, closed=True):
    routing_control: NotRequired[
        "capo_route53_recovery_control_config.types.routing_control.RoutingControl"
    ]
    """<p>Information about the routing control.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeRoutingControlResponse:
    out: DescribeRoutingControlResponse = {}  # type: ignore[typeddict-item]
    if data.get("RoutingControl") is not None:
        import capo_route53_recovery_control_config.types.routing_control

        out["routing_control"] = (
            capo_route53_recovery_control_config.types.routing_control._deserialize_json(
                data["RoutingControl"]
            )
        )
    return out
