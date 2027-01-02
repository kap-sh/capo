"""Generated from Smithy shape ``com.amazonaws.rtbfabric#UpdateTarget``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_rtbfabric.errors import DeserializationError
from capo_rtbfabric.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_rtbfabric.types.link_target
    import capo_rtbfabric.types.routing_rule_target


class UpdateTargetGatewayMember(TypedDict, closed=True):
    gateway: "None"


class UpdateTargetLinkMember(TypedDict, closed=True):
    link: "capo_rtbfabric.types.link_target.LinkTarget"


class UpdateTargetRoutingRuleMember(TypedDict, closed=True):
    routingRule: "capo_rtbfabric.types.routing_rule_target.RoutingRuleTarget"


UpdateTarget: TypeAlias = (
    UpdateTargetGatewayMember
    | UpdateTargetLinkMember
    | UpdateTargetRoutingRuleMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateTarget:
    if data.get("gateway") is not None:
        return {"gateway": None}
    elif data.get("link") is not None:
        import capo_rtbfabric.types.link_target

        return {
            "link": capo_rtbfabric.types.link_target._deserialize_json(data["link"])
        }
    elif data.get("routingRule") is not None:
        import capo_rtbfabric.types.routing_rule_target

        return {
            "routingRule": capo_rtbfabric.types.routing_rule_target._deserialize_json(
                data["routingRule"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("UpdateTarget: no recognized variant key")
