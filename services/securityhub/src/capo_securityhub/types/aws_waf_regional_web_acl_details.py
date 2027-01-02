"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsWafRegionalWebAclDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_waf_regional_web_acl_rules_list
    import capo_securityhub.types.non_empty_string


class AwsWafRegionalWebAclDetails(TypedDict, closed=True):
    default_action: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The action to perform if none of the rules contained in the web ACL match. </p>"""
    metric_name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>A name for the metrics for this web ACL. </p>"""
    name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>A descriptive name for the web ACL. </p>"""
    rules_list: NotRequired[
        "capo_securityhub.types.aws_waf_regional_web_acl_rules_list.AwsWafRegionalWebAclRulesList"
    ]
    """<p>An array that contains the action for each rule in a web ACL, the priority of the rule, and the ID of the rule. </p>"""
    web_acl_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The ID of the web ACL. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsWafRegionalWebAclDetails) -> dict:
    out: dict = {}
    if "default_action" in value:
        out["DefaultAction"] = value["default_action"]
    if "metric_name" in value:
        out["MetricName"] = value["metric_name"]
    if "name" in value:
        out["Name"] = value["name"]
    if "rules_list" in value:
        import capo_securityhub.types.aws_waf_regional_web_acl_rules_list

        out["RulesList"] = (
            capo_securityhub.types.aws_waf_regional_web_acl_rules_list._serialize_json(
                value["rules_list"]
            )
        )
    if "web_acl_id" in value:
        out["WebAclId"] = value["web_acl_id"]
    return out


def _deserialize_json(data: dict) -> AwsWafRegionalWebAclDetails:
    out: AwsWafRegionalWebAclDetails = {}  # type: ignore[typeddict-item]
    if data.get("DefaultAction") is not None:
        out["default_action"] = data["DefaultAction"]
    if data.get("MetricName") is not None:
        out["metric_name"] = data["MetricName"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("RulesList") is not None:
        import capo_securityhub.types.aws_waf_regional_web_acl_rules_list

        out["rules_list"] = (
            capo_securityhub.types.aws_waf_regional_web_acl_rules_list._deserialize_json(
                data["RulesList"]
            )
        )
    if data.get("WebAclId") is not None:
        out["web_acl_id"] = data["WebAclId"]
    return out
