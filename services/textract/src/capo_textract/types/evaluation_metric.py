"""Generated from Smithy shape ``com.amazonaws.textract#EvaluationMetric``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_textract.types.float


class EvaluationMetric(TypedDict, closed=True):
    f1_score: "capo_textract.types.float.Float"
    """<p>The F1 score for an adapter version.</p>"""
    precision: "capo_textract.types.float.Float"
    """<p>The Precision score for an adapter version.</p>"""
    recall: "capo_textract.types.float.Float"
    """<p>The Recall score for an adapter version.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EvaluationMetric:
    out: EvaluationMetric = {}  # type: ignore[typeddict-item]
    if data.get("F1Score") is not None:
        out["f1_score"] = float(data["F1Score"])
    else:
        out["f1_score"] = 0
    if data.get("Precision") is not None:
        out["precision"] = float(data["Precision"])
    else:
        out["precision"] = 0
    if data.get("Recall") is not None:
        out["recall"] = float(data["Recall"])
    else:
        out["recall"] = 0
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> EvaluationMetric:
    out: EvaluationMetric = {}  # type: ignore[typeddict-item]
    if data.get("F1Score") is not None:
        out["f1_score"] = float(data["F1Score"])
    else:
        out["f1_score"] = 0
    if data.get("Precision") is not None:
        out["precision"] = float(data["Precision"])
    else:
        out["precision"] = 0
    if data.get("Recall") is not None:
        out["recall"] = float(data["Recall"])
    else:
        out["recall"] = 0
    return out
