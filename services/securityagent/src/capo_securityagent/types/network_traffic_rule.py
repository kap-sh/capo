"""Generated from Smithy shape ``com.amazonaws.securityagent#NetworkTrafficRule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.network_traffic_rule_effect
    import capo_securityagent.types.network_traffic_rule_type


class NetworkTrafficRule(TypedDict, closed=True):
    effect: NotRequired[
        "capo_securityagent.types.network_traffic_rule_effect.NetworkTrafficRuleEffect"
    ]
    """<p>The effect of the rule. Valid values are ALLOW and DENY.</p>"""
    pattern: NotRequired["str"]
    """<p>The URL pattern to match for the rule.</p>"""
    network_traffic_rule_type: NotRequired[
        "capo_securityagent.types.network_traffic_rule_type.NetworkTrafficRuleType"
    ]
    """<p>The type of the network traffic rule. Currently, only URL is supported.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NetworkTrafficRule) -> dict:
    out: dict = {}
    if "effect" in value:
        import capo_securityagent.types.network_traffic_rule_effect

        out["effect"] = (
            capo_securityagent.types.network_traffic_rule_effect._serialize_json(
                value["effect"]
            )
        )
    if "pattern" in value:
        out["pattern"] = value["pattern"]
    if "network_traffic_rule_type" in value:
        import capo_securityagent.types.network_traffic_rule_type

        out["networkTrafficRuleType"] = (
            capo_securityagent.types.network_traffic_rule_type._serialize_json(
                value["network_traffic_rule_type"]
            )
        )
    return out


def _deserialize_json(data: dict) -> NetworkTrafficRule:
    out: NetworkTrafficRule = {}  # type: ignore[typeddict-item]
    if data.get("effect") is not None:
        import capo_securityagent.types.network_traffic_rule_effect

        out["effect"] = (
            capo_securityagent.types.network_traffic_rule_effect._deserialize_json(
                data["effect"]
            )
        )
    if data.get("pattern") is not None:
        out["pattern"] = data["pattern"]
    if data.get("networkTrafficRuleType") is not None:
        import capo_securityagent.types.network_traffic_rule_type

        out["network_traffic_rule_type"] = (
            capo_securityagent.types.network_traffic_rule_type._deserialize_json(
                data["networkTrafficRuleType"]
            )
        )
    return out
