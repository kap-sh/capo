"""Generated from Smithy shape ``com.amazonaws.cloudwatch#EnableInsightRulesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudwatch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudwatch.types.batch_failures


class EnableInsightRulesOutput(TypedDict, closed=True):
    failures: NotRequired["capo_cloudwatch.types.batch_failures.BatchFailures"]
    """<p>An array listing the rules that could not be enabled. You cannot disable or enable built-in rules.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> EnableInsightRulesOutput:
    out: EnableInsightRulesOutput = {}  # type: ignore[typeddict-item]
    if data.get("Failures") is not None:
        import capo_cloudwatch.types.batch_failures

        out["failures"] = (
            capo_cloudwatch.types.batch_failures._deserialize_aws_json_1_0(
                data["Failures"]
            )
        )
    return out


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> EnableInsightRulesOutput:
    out: EnableInsightRulesOutput = {}  # type: ignore[typeddict-item]
    child_failures = el.find("Failures")
    if child_failures is not None:
        import capo_cloudwatch.types.batch_failures

        out["failures"] = capo_cloudwatch.types.batch_failures._deserialize_query(
            child_failures
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> EnableInsightRulesOutput:
    out: EnableInsightRulesOutput = {}  # type: ignore[typeddict-item]
    if data.get("Failures") is not None:
        import capo_cloudwatch.types.batch_failures

        out["failures"] = capo_cloudwatch.types.batch_failures._deserialize_cbor(
            data["Failures"]
        )
    return out
