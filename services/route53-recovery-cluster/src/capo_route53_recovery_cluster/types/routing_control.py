"""Generated from Smithy shape ``com.amazonaws.route53recoverycluster#RoutingControl``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_cluster.types.arn
    import capo_route53_recovery_cluster.types.control_panel_name
    import capo_route53_recovery_cluster.types.owner
    import capo_route53_recovery_cluster.types.routing_control_name
    import capo_route53_recovery_cluster.types.routing_control_state


class RoutingControl(TypedDict, closed=True):
    control_panel_arn: NotRequired["capo_route53_recovery_cluster.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the control panel where the routing control is located.</p>"""
    control_panel_name: NotRequired[
        "capo_route53_recovery_cluster.types.control_panel_name.ControlPanelName"
    ]
    """<p>The name of the control panel where the routing control is located. Only ASCII characters are supported for control panel names.</p>"""
    routing_control_arn: NotRequired["capo_route53_recovery_cluster.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the routing control.</p>"""
    routing_control_name: NotRequired[
        "capo_route53_recovery_cluster.types.routing_control_name.RoutingControlName"
    ]
    """<p>The name of the routing control.</p>"""
    routing_control_state: NotRequired[
        "capo_route53_recovery_cluster.types.routing_control_state.RoutingControlState"
    ]
    """<p>The current state of the routing control. When a routing control state is set to ON, traffic flows to a cell. When the state is set to OFF, traffic does not flow. </p>"""
    owner: NotRequired["capo_route53_recovery_cluster.types.owner.Owner"]
    """<p>The Amazon Web Services account ID of the routing control owner.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> RoutingControl:
    out: RoutingControl = {}  # type: ignore[typeddict-item]
    if data.get("ControlPanelArn") is not None:
        out["control_panel_arn"] = data["ControlPanelArn"]
    if data.get("ControlPanelName") is not None:
        out["control_panel_name"] = data["ControlPanelName"]
    if data.get("RoutingControlArn") is not None:
        out["routing_control_arn"] = data["RoutingControlArn"]
    if data.get("RoutingControlName") is not None:
        out["routing_control_name"] = data["RoutingControlName"]
    if data.get("RoutingControlState") is not None:
        import capo_route53_recovery_cluster.types.routing_control_state

        out["routing_control_state"] = (
            capo_route53_recovery_cluster.types.routing_control_state._deserialize_aws_json_1_0(
                data["RoutingControlState"]
            )
        )
    if data.get("Owner") is not None:
        out["owner"] = data["Owner"]
    return out
