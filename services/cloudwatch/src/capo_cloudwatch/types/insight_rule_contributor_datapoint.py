"""Generated from Smithy shape ``com.amazonaws.cloudwatch#InsightRuleContributorDatapoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudwatch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudwatch.types.insight_rule_unbound_double
    import capo_cloudwatch.types.timestamp


class InsightRuleContributorDatapoint(TypedDict, closed=True):
    timestamp: NotRequired["capo_cloudwatch.types.timestamp.Timestamp"]
    """<p>The timestamp of the data point.</p>"""
    approximate_value: NotRequired[
        "capo_cloudwatch.types.insight_rule_unbound_double.InsightRuleUnboundDouble"
    ]
    """<p>The approximate value that this contributor added during this timestamp.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> InsightRuleContributorDatapoint:
    out: InsightRuleContributorDatapoint = {}  # type: ignore[typeddict-item]
    if data.get("Timestamp") is not None:
        import capo_cloudwatch.types.timestamp

        out["timestamp"] = capo_cloudwatch.types.timestamp._deserialize_aws_json_1_0(
            data["Timestamp"]
        )
    if data.get("ApproximateValue") is not None:
        out["approximate_value"] = float(data["ApproximateValue"])
    return out


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> InsightRuleContributorDatapoint:
    out: InsightRuleContributorDatapoint = {}  # type: ignore[typeddict-item]
    child_timestamp = el.find("Timestamp")
    if child_timestamp is not None:
        import capo_cloudwatch.types.timestamp

        out["timestamp"] = capo_cloudwatch.types.timestamp._deserialize_query(
            child_timestamp
        )
    child_approximate_value = el.find("ApproximateValue")
    if child_approximate_value is not None:
        out["approximate_value"] = float(child_approximate_value.text or "")
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> InsightRuleContributorDatapoint:
    out: InsightRuleContributorDatapoint = {}  # type: ignore[typeddict-item]
    if data.get("Timestamp") is not None:
        import capo_cloudwatch.types.timestamp

        out["timestamp"] = capo_cloudwatch.types.timestamp._deserialize_cbor(
            data["Timestamp"]
        )
    if data.get("ApproximateValue") is not None:
        out["approximate_value"] = float(data["ApproximateValue"])
    return out
