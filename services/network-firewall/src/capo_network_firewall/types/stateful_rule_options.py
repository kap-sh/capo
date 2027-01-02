"""Generated from Smithy shape ``com.amazonaws.networkfirewall#StatefulRuleOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_firewall.types.rule_order


class StatefulRuleOptions(TypedDict, closed=True):
    rule_order: NotRequired["capo_network_firewall.types.rule_order.RuleOrder"]
    """<p>Indicates how to manage the order of the rule evaluation for the rule group. <code>DEFAULT_ACTION_ORDER</code> is the default behavior. Stateful rules are provided to the rule engine as Suricata compatible strings, and Suricata evaluates them based on certain settings. For more information, see <a href="https://docs.aws.amazon.com/network-firewall/latest/developerguide/suricata-rule-evaluation-order.html">Evaluation order for stateful rules</a> in the <i>Network Firewall Developer Guide</i>. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: StatefulRuleOptions) -> dict:
    out: dict = {}
    if "rule_order" in value:
        import capo_network_firewall.types.rule_order

        out["RuleOrder"] = (
            capo_network_firewall.types.rule_order._serialize_aws_json_1_0(
                value["rule_order"]
            )
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> StatefulRuleOptions:
    out: StatefulRuleOptions = {}  # type: ignore[typeddict-item]
    if data.get("RuleOrder") is not None:
        import capo_network_firewall.types.rule_order

        out["rule_order"] = (
            capo_network_firewall.types.rule_order._deserialize_aws_json_1_0(
                data["RuleOrder"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StatefulRuleOptions) -> dict:
    out: dict = {}
    if "rule_order" in value:
        import capo_network_firewall.types.rule_order

        out["RuleOrder"] = capo_network_firewall.types.rule_order._serialize_cbor(
            value["rule_order"]
        )
    return out


def _deserialize_cbor(data: dict) -> StatefulRuleOptions:
    out: StatefulRuleOptions = {}  # type: ignore[typeddict-item]
    if data.get("RuleOrder") is not None:
        import capo_network_firewall.types.rule_order

        out["rule_order"] = capo_network_firewall.types.rule_order._deserialize_cbor(
            data["RuleOrder"]
        )
    return out
