"""Generated from Smithy shape ``com.amazonaws.vpclattice#CreateListenerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.listener_arn
    import capo_vpc_lattice.types.listener_id
    import capo_vpc_lattice.types.listener_name
    import capo_vpc_lattice.types.listener_protocol
    import capo_vpc_lattice.types.port
    import capo_vpc_lattice.types.rule_action
    import capo_vpc_lattice.types.service_arn
    import capo_vpc_lattice.types.service_id


class CreateListenerResponse(TypedDict, closed=True):
    arn: NotRequired["capo_vpc_lattice.types.listener_arn.ListenerArn"]
    """<p>The Amazon Resource Name (ARN) of the listener.</p>"""
    id: NotRequired["capo_vpc_lattice.types.listener_id.ListenerId"]
    """<p>The ID of the listener.</p>"""
    name: NotRequired["capo_vpc_lattice.types.listener_name.ListenerName"]
    """<p>The name of the listener.</p>"""
    protocol: NotRequired["capo_vpc_lattice.types.listener_protocol.ListenerProtocol"]
    """<p>The protocol of the listener.</p>"""
    port: NotRequired["capo_vpc_lattice.types.port.Port"]
    """<p>The port number of the listener.</p>"""
    service_arn: NotRequired["capo_vpc_lattice.types.service_arn.ServiceArn"]
    """<p>The Amazon Resource Name (ARN) of the service.</p>"""
    service_id: NotRequired["capo_vpc_lattice.types.service_id.ServiceId"]
    """<p>The ID of the service.</p>"""
    default_action: NotRequired["capo_vpc_lattice.types.rule_action.RuleAction"]
    """<p>The action for the default rule.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateListenerResponse:
    out: CreateListenerResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("protocol") is not None:
        out["protocol"] = data["protocol"]
    if data.get("port") is not None:
        out["port"] = data["port"]
    if data.get("serviceArn") is not None:
        out["service_arn"] = data["serviceArn"]
    if data.get("serviceId") is not None:
        out["service_id"] = data["serviceId"]
    if data.get("defaultAction") is not None:
        import capo_vpc_lattice.types.rule_action

        out["default_action"] = capo_vpc_lattice.types.rule_action._deserialize_json(
            data["defaultAction"]
        )
    return out
