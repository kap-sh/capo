"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsNetworkFirewallRuleGroupDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.rule_group_details


class AwsNetworkFirewallRuleGroupDetails(TypedDict, closed=True):
    capacity: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The maximum number of operating resources that this rule group can use.</p>"""
    description: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>A description of the rule group.</p>"""
    rule_group: NotRequired[
        "capo_securityhub.types.rule_group_details.RuleGroupDetails"
    ]
    """<p>Details about the rule group.</p>"""
    rule_group_arn: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The ARN of the rule group.</p>"""
    rule_group_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The identifier of the rule group.</p>"""
    rule_group_name: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The descriptive name of the rule group.</p>"""
    type: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The type of rule group. A rule group can be stateful or stateless.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsNetworkFirewallRuleGroupDetails) -> dict:
    out: dict = {}
    if "capacity" in value:
        out["Capacity"] = value["capacity"]
    if "description" in value:
        out["Description"] = value["description"]
    if "rule_group" in value:
        import capo_securityhub.types.rule_group_details

        out["RuleGroup"] = capo_securityhub.types.rule_group_details._serialize_json(
            value["rule_group"]
        )
    if "rule_group_arn" in value:
        out["RuleGroupArn"] = value["rule_group_arn"]
    if "rule_group_id" in value:
        out["RuleGroupId"] = value["rule_group_id"]
    if "rule_group_name" in value:
        out["RuleGroupName"] = value["rule_group_name"]
    if "type" in value:
        out["Type"] = value["type"]
    return out


def _deserialize_json(data: dict) -> AwsNetworkFirewallRuleGroupDetails:
    out: AwsNetworkFirewallRuleGroupDetails = {}  # type: ignore[typeddict-item]
    if data.get("Capacity") is not None:
        out["capacity"] = data["Capacity"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("RuleGroup") is not None:
        import capo_securityhub.types.rule_group_details

        out["rule_group"] = capo_securityhub.types.rule_group_details._deserialize_json(
            data["RuleGroup"]
        )
    if data.get("RuleGroupArn") is not None:
        out["rule_group_arn"] = data["RuleGroupArn"]
    if data.get("RuleGroupId") is not None:
        out["rule_group_id"] = data["RuleGroupId"]
    if data.get("RuleGroupName") is not None:
        out["rule_group_name"] = data["RuleGroupName"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    return out
