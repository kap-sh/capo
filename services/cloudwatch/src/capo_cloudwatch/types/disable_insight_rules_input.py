"""Generated from Smithy shape ``com.amazonaws.cloudwatch#DisableInsightRulesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch.types.insight_rule_names


class DisableInsightRulesInput(TypedDict, closed=True):
    rule_names: NotRequired["capo_cloudwatch.types.insight_rule_names.InsightRuleNames"]
    """<p>An array of the rule names to disable. If you need to find out the names of your rules, use <a href="https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_DescribeInsightRules.html">DescribeInsightRules</a>.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DisableInsightRulesInput) -> dict:
    out: dict = {}
    if "rule_names" in value:
        import capo_cloudwatch.types.insight_rule_names

        out["RuleNames"] = (
            capo_cloudwatch.types.insight_rule_names._serialize_aws_json_1_0(
                value["rule_names"]
            )
        )
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    value: DisableInsightRulesInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "rule_names" in value:
        import capo_cloudwatch.types.insight_rule_names

        capo_cloudwatch.types.insight_rule_names._serialize_query(
            value["rule_names"], pairs, f"{key_prefix}RuleNames"
        )


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DisableInsightRulesInput) -> dict:
    out: dict = {}
    if "rule_names" in value:
        import capo_cloudwatch.types.insight_rule_names

        out["RuleNames"] = capo_cloudwatch.types.insight_rule_names._serialize_cbor(
            value["rule_names"]
        )
    return out
