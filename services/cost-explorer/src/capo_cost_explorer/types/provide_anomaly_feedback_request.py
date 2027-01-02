"""Generated from Smithy shape ``com.amazonaws.costexplorer#ProvideAnomalyFeedbackRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.anomaly_feedback_type
    import capo_cost_explorer.types.generic_string


class ProvideAnomalyFeedbackRequest(TypedDict, closed=True):
    anomaly_id: "capo_cost_explorer.types.generic_string.GenericString"
    """<p>A cost anomaly ID. </p>"""
    feedback: "capo_cost_explorer.types.anomaly_feedback_type.AnomalyFeedbackType"
    """<p>Describes whether the cost anomaly was a planned activity or you considered it an anomaly. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProvideAnomalyFeedbackRequest) -> dict:
    out: dict = {}
    out["AnomalyId"] = value["anomaly_id"]
    import capo_cost_explorer.types.anomaly_feedback_type

    out["Feedback"] = (
        capo_cost_explorer.types.anomaly_feedback_type._serialize_aws_json_1_1(
            value["feedback"]
        )
    )
    return out
