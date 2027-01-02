"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#ReasonCodeSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer.types.finding_reason_code
    import capo_compute_optimizer.types.summary_value


class ReasonCodeSummary(TypedDict, closed=True):
    name: NotRequired[
        "capo_compute_optimizer.types.finding_reason_code.FindingReasonCode"
    ]
    """<p>The name of the finding reason code.</p>"""
    value: "capo_compute_optimizer.types.summary_value.SummaryValue"
    """<p>The value of the finding reason code summary.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ReasonCodeSummary:
    out: ReasonCodeSummary = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        import capo_compute_optimizer.types.finding_reason_code

        out["name"] = (
            capo_compute_optimizer.types.finding_reason_code._deserialize_aws_json_1_0(
                data["name"]
            )
        )
    if data.get("value") is not None:
        out["value"] = float(data["value"])
    else:
        out["value"] = 0
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ReasonCodeSummary:
    out: ReasonCodeSummary = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        import capo_compute_optimizer.types.finding_reason_code

        out["name"] = (
            capo_compute_optimizer.types.finding_reason_code._deserialize_cbor(
                data["name"]
            )
        )
    if data.get("value") is not None:
        out["value"] = float(data["value"])
    else:
        out["value"] = 0
    return out
