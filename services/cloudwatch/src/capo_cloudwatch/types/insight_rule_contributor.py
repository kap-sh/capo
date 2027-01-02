"""Generated from Smithy shape ``com.amazonaws.cloudwatch#InsightRuleContributor``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudwatch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudwatch.types.insight_rule_contributor_datapoints
    import capo_cloudwatch.types.insight_rule_contributor_keys
    import capo_cloudwatch.types.insight_rule_unbound_double


class InsightRuleContributor(TypedDict, closed=True):
    keys: NotRequired[
        "capo_cloudwatch.types.insight_rule_contributor_keys.InsightRuleContributorKeys"
    ]
    """<p>One of the log entry field keywords that is used to define contributors for this rule.</p>"""
    approximate_aggregate_value: NotRequired[
        "capo_cloudwatch.types.insight_rule_unbound_double.InsightRuleUnboundDouble"
    ]
    """<p>An approximation of the aggregate value that comes from this contributor.</p>"""
    datapoints: NotRequired[
        "capo_cloudwatch.types.insight_rule_contributor_datapoints.InsightRuleContributorDatapoints"
    ]
    """<p>An array of the data points where this contributor is present. Only the data points when this contributor appeared are included in the array.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> InsightRuleContributor:
    out: InsightRuleContributor = {}  # type: ignore[typeddict-item]
    if data.get("Keys") is not None:
        import capo_cloudwatch.types.insight_rule_contributor_keys

        out["keys"] = (
            capo_cloudwatch.types.insight_rule_contributor_keys._deserialize_aws_json_1_0(
                data["Keys"]
            )
        )
    if data.get("ApproximateAggregateValue") is not None:
        out["approximate_aggregate_value"] = float(data["ApproximateAggregateValue"])
    if data.get("Datapoints") is not None:
        import capo_cloudwatch.types.insight_rule_contributor_datapoints

        out["datapoints"] = (
            capo_cloudwatch.types.insight_rule_contributor_datapoints._deserialize_aws_json_1_0(
                data["Datapoints"]
            )
        )
    return out


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> InsightRuleContributor:
    out: InsightRuleContributor = {}  # type: ignore[typeddict-item]
    child_keys = el.find("Keys")
    if child_keys is not None:
        import capo_cloudwatch.types.insight_rule_contributor_keys

        out["keys"] = (
            capo_cloudwatch.types.insight_rule_contributor_keys._deserialize_query(
                child_keys
            )
        )
    child_approximate_aggregate_value = el.find("ApproximateAggregateValue")
    if child_approximate_aggregate_value is not None:
        out["approximate_aggregate_value"] = float(
            child_approximate_aggregate_value.text or ""
        )
    child_datapoints = el.find("Datapoints")
    if child_datapoints is not None:
        import capo_cloudwatch.types.insight_rule_contributor_datapoints

        out["datapoints"] = (
            capo_cloudwatch.types.insight_rule_contributor_datapoints._deserialize_query(
                child_datapoints
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> InsightRuleContributor:
    out: InsightRuleContributor = {}  # type: ignore[typeddict-item]
    if data.get("Keys") is not None:
        import capo_cloudwatch.types.insight_rule_contributor_keys

        out["keys"] = (
            capo_cloudwatch.types.insight_rule_contributor_keys._deserialize_cbor(
                data["Keys"]
            )
        )
    if data.get("ApproximateAggregateValue") is not None:
        out["approximate_aggregate_value"] = float(data["ApproximateAggregateValue"])
    if data.get("Datapoints") is not None:
        import capo_cloudwatch.types.insight_rule_contributor_datapoints

        out["datapoints"] = (
            capo_cloudwatch.types.insight_rule_contributor_datapoints._deserialize_cbor(
                data["Datapoints"]
            )
        )
    return out
