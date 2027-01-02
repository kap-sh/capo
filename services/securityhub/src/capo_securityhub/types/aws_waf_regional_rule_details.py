"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsWafRegionalRuleDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_waf_regional_rule_predicate_list
    import capo_securityhub.types.non_empty_string


class AwsWafRegionalRuleDetails(TypedDict, closed=True):
    metric_name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>A name for the metrics for the rule. </p>"""
    name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>A descriptive name for the rule. </p>"""
    predicate_list: NotRequired[
        "capo_securityhub.types.aws_waf_regional_rule_predicate_list.AwsWafRegionalRulePredicateList"
    ]
    """<p>Specifies the <code>ByteMatchSet</code>, <code>IPSet</code>, <code>SqlInjectionMatchSet</code>, <code>XssMatchSet</code>, <code>RegexMatchSet</code>, <code>GeoMatchSet</code>, and <code>SizeConstraintSet</code> objects that you want to add to a rule and, for each object, indicates whether you want to negate the settings. </p>"""
    rule_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The ID of the rule. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsWafRegionalRuleDetails) -> dict:
    out: dict = {}
    if "metric_name" in value:
        out["MetricName"] = value["metric_name"]
    if "name" in value:
        out["Name"] = value["name"]
    if "predicate_list" in value:
        import capo_securityhub.types.aws_waf_regional_rule_predicate_list

        out["PredicateList"] = (
            capo_securityhub.types.aws_waf_regional_rule_predicate_list._serialize_json(
                value["predicate_list"]
            )
        )
    if "rule_id" in value:
        out["RuleId"] = value["rule_id"]
    return out


def _deserialize_json(data: dict) -> AwsWafRegionalRuleDetails:
    out: AwsWafRegionalRuleDetails = {}  # type: ignore[typeddict-item]
    if data.get("MetricName") is not None:
        out["metric_name"] = data["MetricName"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("PredicateList") is not None:
        import capo_securityhub.types.aws_waf_regional_rule_predicate_list

        out["predicate_list"] = (
            capo_securityhub.types.aws_waf_regional_rule_predicate_list._deserialize_json(
                data["PredicateList"]
            )
        )
    if data.get("RuleId") is not None:
        out["rule_id"] = data["RuleId"]
    return out
