"""Generated from Smithy shape ``com.amazonaws.rtbfabric#UpdateParameters``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_rtbfabric.errors import DeserializationError, SerializationError
from capo_rtbfabric.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_rtbfabric.types.link_config_parameters
    import capo_rtbfabric.types.link_flow_parameters
    import capo_rtbfabric.types.responder_gateway_config_parameters
    import capo_rtbfabric.types.routing_rule_parameters


class UpdateParametersResponderGatewayConfigMember(TypedDict, closed=True):
    responderGatewayConfig: "capo_rtbfabric.types.responder_gateway_config_parameters.ResponderGatewayConfigParameters"


class UpdateParametersLinkConfigMember(TypedDict, closed=True):
    linkConfig: "capo_rtbfabric.types.link_config_parameters.LinkConfigParameters"


class UpdateParametersLinkFlowMember(TypedDict, closed=True):
    linkFlow: "capo_rtbfabric.types.link_flow_parameters.LinkFlowParameters"


class UpdateParametersRoutingRuleMember(TypedDict, closed=True):
    routingRule: "capo_rtbfabric.types.routing_rule_parameters.RoutingRuleParameters"


UpdateParameters: TypeAlias = (
    UpdateParametersResponderGatewayConfigMember
    | UpdateParametersLinkConfigMember
    | UpdateParametersLinkFlowMember
    | UpdateParametersRoutingRuleMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: UpdateParameters) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"UpdateParameters: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "responderGatewayConfig" in value:
        import capo_rtbfabric.types.responder_gateway_config_parameters

        return {
            "responderGatewayConfig": capo_rtbfabric.types.responder_gateway_config_parameters.serialize_json(
                value["responderGatewayConfig"]
            )
        }
    elif "linkConfig" in value:
        import capo_rtbfabric.types.link_config_parameters

        return {
            "linkConfig": capo_rtbfabric.types.link_config_parameters.serialize_json(
                value["linkConfig"]
            )
        }
    elif "linkFlow" in value:
        import capo_rtbfabric.types.link_flow_parameters

        return {
            "linkFlow": capo_rtbfabric.types.link_flow_parameters.serialize_json(
                value["linkFlow"]
            )
        }
    elif "routingRule" in value:
        import capo_rtbfabric.types.routing_rule_parameters

        return {
            "routingRule": capo_rtbfabric.types.routing_rule_parameters.serialize_json(
                value["routingRule"]
            )
        }
    else:
        raise SerializationError("UpdateParameters: no variant present")


def deserialize_json(data: dict) -> UpdateParameters:
    if data.get("responderGatewayConfig") is not None:
        import capo_rtbfabric.types.responder_gateway_config_parameters

        return {
            "responderGatewayConfig": capo_rtbfabric.types.responder_gateway_config_parameters.deserialize_json(
                data["responderGatewayConfig"]
            )
        }
    elif data.get("linkConfig") is not None:
        import capo_rtbfabric.types.link_config_parameters

        return {
            "linkConfig": capo_rtbfabric.types.link_config_parameters.deserialize_json(
                data["linkConfig"]
            )
        }
    elif data.get("linkFlow") is not None:
        import capo_rtbfabric.types.link_flow_parameters

        return {
            "linkFlow": capo_rtbfabric.types.link_flow_parameters.deserialize_json(
                data["linkFlow"]
            )
        }
    elif data.get("routingRule") is not None:
        import capo_rtbfabric.types.routing_rule_parameters

        return {
            "routingRule": capo_rtbfabric.types.routing_rule_parameters.deserialize_json(
                data["routingRule"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("UpdateParameters: no recognized variant key")


def redact_sensitive(value: UpdateParameters) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "responderGatewayConfig" in value:
        import capo_rtbfabric.types.responder_gateway_config_parameters

        out["responderGatewayConfig"] = (
            capo_rtbfabric.types.responder_gateway_config_parameters.redact_sensitive(
                value["responderGatewayConfig"]
            )
        )
    return out
