"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsWafv2RulesDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_wafv2_rules_action_details
    import capo_securityhub.types.aws_wafv2_visibility_config_details
    import capo_securityhub.types.integer
    import capo_securityhub.types.non_empty_string


class AwsWafv2RulesDetails(TypedDict, closed=True):
    action: NotRequired[
        "capo_securityhub.types.aws_wafv2_rules_action_details.AwsWafv2RulesActionDetails"
    ]
    """<p> The action that WAF should take on a web request when it matches the rule statement. Settings at the web ACL level can override the rule action setting. </p>"""
    name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The name of the rule. </p>"""
    override_action: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p> The action to use in the place of the action that results from the rule group evaluation. </p>"""
    priority: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p> If you define more than one Rule in a WebACL, WAF evaluates each request against the Rules in order based on the value of <code>Priority</code>. WAF processes rules with lower priority first. The priorities don't need to be consecutive, but they must all be different. </p>"""
    visibility_config: NotRequired[
        "capo_securityhub.types.aws_wafv2_visibility_config_details.AwsWafv2VisibilityConfigDetails"
    ]
    """<p> Defines and enables Amazon CloudWatch metrics and web request sample collection. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsWafv2RulesDetails) -> dict:
    out: dict = {}
    if "action" in value:
        import capo_securityhub.types.aws_wafv2_rules_action_details

        out["Action"] = (
            capo_securityhub.types.aws_wafv2_rules_action_details._serialize_json(
                value["action"]
            )
        )
    if "name" in value:
        out["Name"] = value["name"]
    if "override_action" in value:
        out["OverrideAction"] = value["override_action"]
    if "priority" in value:
        out["Priority"] = value["priority"]
    if "visibility_config" in value:
        import capo_securityhub.types.aws_wafv2_visibility_config_details

        out["VisibilityConfig"] = (
            capo_securityhub.types.aws_wafv2_visibility_config_details._serialize_json(
                value["visibility_config"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AwsWafv2RulesDetails:
    out: AwsWafv2RulesDetails = {}  # type: ignore[typeddict-item]
    if data.get("Action") is not None:
        import capo_securityhub.types.aws_wafv2_rules_action_details

        out["action"] = (
            capo_securityhub.types.aws_wafv2_rules_action_details._deserialize_json(
                data["Action"]
            )
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("OverrideAction") is not None:
        out["override_action"] = data["OverrideAction"]
    if data.get("Priority") is not None:
        out["priority"] = data["Priority"]
    if data.get("VisibilityConfig") is not None:
        import capo_securityhub.types.aws_wafv2_visibility_config_details

        out["visibility_config"] = (
            capo_securityhub.types.aws_wafv2_visibility_config_details._deserialize_json(
                data["VisibilityConfig"]
            )
        )
    return out
