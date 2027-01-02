"""Generated from Smithy shape ``com.amazonaws.comprehend#FlywheelModelEvaluationMetrics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.double


class FlywheelModelEvaluationMetrics(TypedDict, closed=True):
    average_f1_score: NotRequired["capo_comprehend.types.double.Double"]
    """<p>The average F1 score from the evaluation metrics.</p>"""
    average_precision: NotRequired["capo_comprehend.types.double.Double"]
    """<p>Average precision metric for the model.</p>"""
    average_recall: NotRequired["capo_comprehend.types.double.Double"]
    """<p>Average recall metric for the model.</p>"""
    average_accuracy: NotRequired["capo_comprehend.types.double.Double"]
    """<p>Average accuracy metric for the model.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FlywheelModelEvaluationMetrics:
    out: FlywheelModelEvaluationMetrics = {}  # type: ignore[typeddict-item]
    if data.get("AverageF1Score") is not None:
        out["average_f1_score"] = float(data["AverageF1Score"])
    if data.get("AveragePrecision") is not None:
        out["average_precision"] = float(data["AveragePrecision"])
    if data.get("AverageRecall") is not None:
        out["average_recall"] = float(data["AverageRecall"])
    if data.get("AverageAccuracy") is not None:
        out["average_accuracy"] = float(data["AverageAccuracy"])
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> FlywheelModelEvaluationMetrics:
    out: FlywheelModelEvaluationMetrics = {}  # type: ignore[typeddict-item]
    if data.get("AverageF1Score") is not None:
        out["average_f1_score"] = float(data["AverageF1Score"])
    if data.get("AveragePrecision") is not None:
        out["average_precision"] = float(data["AveragePrecision"])
    if data.get("AverageRecall") is not None:
        out["average_recall"] = float(data["AverageRecall"])
    if data.get("AverageAccuracy") is not None:
        out["average_accuracy"] = float(data["AverageAccuracy"])
    return out
