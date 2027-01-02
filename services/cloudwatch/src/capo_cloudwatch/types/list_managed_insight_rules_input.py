"""Generated from Smithy shape ``com.amazonaws.cloudwatch#ListManagedInsightRulesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch.types.amazon_resource_name
    import capo_cloudwatch.types.insight_rule_max_results
    import capo_cloudwatch.types.next_token


class ListManagedInsightRulesInput(TypedDict, closed=True):
    resource_arn: NotRequired[
        "capo_cloudwatch.types.amazon_resource_name.AmazonResourceName"
    ]
    """<p> The ARN of an Amazon Web Services resource that has managed Contributor Insights rules. </p>"""
    next_token: NotRequired["capo_cloudwatch.types.next_token.NextToken"]
    """<p> Include this value to get the next set of rules if the value was returned by the previous operation. </p>"""
    max_results: NotRequired[
        "capo_cloudwatch.types.insight_rule_max_results.InsightRuleMaxResults"
    ]
    """<p> The maximum number of results to return in one operation. If you omit this parameter, the default number is used. The default number is <code>100</code>. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListManagedInsightRulesInput) -> dict:
    out: dict = {}
    if "resource_arn" in value:
        out["ResourceARN"] = value["resource_arn"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    value: ListManagedInsightRulesInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource_arn" in value:
        pairs.append((f"{key_prefix}ResourceARN", str(value["resource_arn"])))
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListManagedInsightRulesInput) -> dict:
    out: dict = {}
    if "resource_arn" in value:
        out["ResourceARN"] = value["resource_arn"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
