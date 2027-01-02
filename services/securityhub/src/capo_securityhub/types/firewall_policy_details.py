"""Generated from Smithy shape ``com.amazonaws.securityhub#FirewallPolicyDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.firewall_policy_stateful_rule_group_references_list
    import capo_securityhub.types.firewall_policy_stateless_custom_actions_list
    import capo_securityhub.types.firewall_policy_stateless_rule_group_references_list
    import capo_securityhub.types.non_empty_string_list


class FirewallPolicyDetails(TypedDict, closed=True):
    stateful_rule_group_references: NotRequired[
        "capo_securityhub.types.firewall_policy_stateful_rule_group_references_list.FirewallPolicyStatefulRuleGroupReferencesList"
    ]
    """<p>The stateful rule groups that are used in the firewall policy.</p>"""
    stateless_custom_actions: NotRequired[
        "capo_securityhub.types.firewall_policy_stateless_custom_actions_list.FirewallPolicyStatelessCustomActionsList"
    ]
    """<p>The custom action definitions that are available to use in the firewall policy's <code>StatelessDefaultActions</code> setting.</p>"""
    stateless_default_actions: NotRequired[
        "capo_securityhub.types.non_empty_string_list.NonEmptyStringList"
    ]
    """<p>The actions to take on a packet if it doesn't match any of the stateless rules in the policy.</p> <p>You must specify a standard action (<code>aws:pass</code>, <code>aws:drop</code>, <code>aws:forward_to_sfe</code>), and can optionally include a custom action from <code>StatelessCustomActions</code>. </p>"""
    stateless_fragment_default_actions: NotRequired[
        "capo_securityhub.types.non_empty_string_list.NonEmptyStringList"
    ]
    """<p>The actions to take on a fragmented UDP packet if it doesn't match any of the stateless rules in the policy.</p> <p>You must specify a standard action (<code>aws:pass</code>, <code>aws:drop</code>, <code>aws:forward_to_sfe</code>), and can optionally include a custom action from <code>StatelessCustomActions</code>. </p>"""
    stateless_rule_group_references: NotRequired[
        "capo_securityhub.types.firewall_policy_stateless_rule_group_references_list.FirewallPolicyStatelessRuleGroupReferencesList"
    ]
    """<p>The stateless rule groups that are used in the firewall policy.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FirewallPolicyDetails) -> dict:
    out: dict = {}
    if "stateful_rule_group_references" in value:
        import capo_securityhub.types.firewall_policy_stateful_rule_group_references_list

        out["StatefulRuleGroupReferences"] = (
            capo_securityhub.types.firewall_policy_stateful_rule_group_references_list._serialize_json(
                value["stateful_rule_group_references"]
            )
        )
    if "stateless_custom_actions" in value:
        import capo_securityhub.types.firewall_policy_stateless_custom_actions_list

        out["StatelessCustomActions"] = (
            capo_securityhub.types.firewall_policy_stateless_custom_actions_list._serialize_json(
                value["stateless_custom_actions"]
            )
        )
    if "stateless_default_actions" in value:
        import capo_securityhub.types.non_empty_string_list

        out["StatelessDefaultActions"] = (
            capo_securityhub.types.non_empty_string_list._serialize_json(
                value["stateless_default_actions"]
            )
        )
    if "stateless_fragment_default_actions" in value:
        import capo_securityhub.types.non_empty_string_list

        out["StatelessFragmentDefaultActions"] = (
            capo_securityhub.types.non_empty_string_list._serialize_json(
                value["stateless_fragment_default_actions"]
            )
        )
    if "stateless_rule_group_references" in value:
        import capo_securityhub.types.firewall_policy_stateless_rule_group_references_list

        out["StatelessRuleGroupReferences"] = (
            capo_securityhub.types.firewall_policy_stateless_rule_group_references_list._serialize_json(
                value["stateless_rule_group_references"]
            )
        )
    return out


def _deserialize_json(data: dict) -> FirewallPolicyDetails:
    out: FirewallPolicyDetails = {}  # type: ignore[typeddict-item]
    if data.get("StatefulRuleGroupReferences") is not None:
        import capo_securityhub.types.firewall_policy_stateful_rule_group_references_list

        out["stateful_rule_group_references"] = (
            capo_securityhub.types.firewall_policy_stateful_rule_group_references_list._deserialize_json(
                data["StatefulRuleGroupReferences"]
            )
        )
    if data.get("StatelessCustomActions") is not None:
        import capo_securityhub.types.firewall_policy_stateless_custom_actions_list

        out["stateless_custom_actions"] = (
            capo_securityhub.types.firewall_policy_stateless_custom_actions_list._deserialize_json(
                data["StatelessCustomActions"]
            )
        )
    if data.get("StatelessDefaultActions") is not None:
        import capo_securityhub.types.non_empty_string_list

        out["stateless_default_actions"] = (
            capo_securityhub.types.non_empty_string_list._deserialize_json(
                data["StatelessDefaultActions"]
            )
        )
    if data.get("StatelessFragmentDefaultActions") is not None:
        import capo_securityhub.types.non_empty_string_list

        out["stateless_fragment_default_actions"] = (
            capo_securityhub.types.non_empty_string_list._deserialize_json(
                data["StatelessFragmentDefaultActions"]
            )
        )
    if data.get("StatelessRuleGroupReferences") is not None:
        import capo_securityhub.types.firewall_policy_stateless_rule_group_references_list

        out["stateless_rule_group_references"] = (
            capo_securityhub.types.firewall_policy_stateless_rule_group_references_list._deserialize_json(
                data["StatelessRuleGroupReferences"]
            )
        )
    return out
