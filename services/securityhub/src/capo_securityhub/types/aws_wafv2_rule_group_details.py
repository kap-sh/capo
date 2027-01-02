"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsWafv2RuleGroupDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_wafv2_rules_list
    import capo_securityhub.types.aws_wafv2_visibility_config_details
    import capo_securityhub.types.long
    import capo_securityhub.types.non_empty_string


class AwsWafv2RuleGroupDetails(TypedDict, closed=True):
    capacity: NotRequired["capo_securityhub.types.long.Long"]
    """<p> The web ACL capacity units (WCUs) required for this rule group. </p>"""
    description: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> A description of the rule group that helps with identification. </p>"""
    id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> A unique identifier for the rule group. </p>"""
    name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The name of the rule group. You cannot change the name of a rule group after you create it. </p>"""
    arn: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The Amazon Resource Name (ARN) of the entity. </p>"""
    rules: NotRequired["capo_securityhub.types.aws_wafv2_rules_list.AwsWafv2RulesList"]
    """<p> The Rule statements used to identify the web requests that you want to allow, block, or count. Each rule includes one top-level statement that WAF uses to identify matching web requests, and parameters that govern how WAF handles them. </p>"""
    scope: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> Specifies whether the rule group is for an Amazon CloudFront distribution or for a regional application. A regional application can be an Application Load Balancer (ALB), an Amazon API Gateway REST API, an AppSync GraphQL API, or an Amazon Cognito user pool. </p>"""
    visibility_config: NotRequired[
        "capo_securityhub.types.aws_wafv2_visibility_config_details.AwsWafv2VisibilityConfigDetails"
    ]
    """<p> Defines and enables Amazon CloudWatch metrics and web request sample collection. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsWafv2RuleGroupDetails) -> dict:
    out: dict = {}
    if "capacity" in value:
        out["Capacity"] = value["capacity"]
    if "description" in value:
        out["Description"] = value["description"]
    if "id" in value:
        out["Id"] = value["id"]
    if "name" in value:
        out["Name"] = value["name"]
    if "arn" in value:
        out["Arn"] = value["arn"]
    if "rules" in value:
        import capo_securityhub.types.aws_wafv2_rules_list

        out["Rules"] = capo_securityhub.types.aws_wafv2_rules_list._serialize_json(
            value["rules"]
        )
    if "scope" in value:
        out["Scope"] = value["scope"]
    if "visibility_config" in value:
        import capo_securityhub.types.aws_wafv2_visibility_config_details

        out["VisibilityConfig"] = (
            capo_securityhub.types.aws_wafv2_visibility_config_details._serialize_json(
                value["visibility_config"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AwsWafv2RuleGroupDetails:
    out: AwsWafv2RuleGroupDetails = {}  # type: ignore[typeddict-item]
    if data.get("Capacity") is not None:
        out["capacity"] = data["Capacity"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Rules") is not None:
        import capo_securityhub.types.aws_wafv2_rules_list

        out["rules"] = capo_securityhub.types.aws_wafv2_rules_list._deserialize_json(
            data["Rules"]
        )
    if data.get("Scope") is not None:
        out["scope"] = data["Scope"]
    if data.get("VisibilityConfig") is not None:
        import capo_securityhub.types.aws_wafv2_visibility_config_details

        out["visibility_config"] = (
            capo_securityhub.types.aws_wafv2_visibility_config_details._deserialize_json(
                data["VisibilityConfig"]
            )
        )
    return out
