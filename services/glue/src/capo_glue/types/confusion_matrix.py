"""Generated from Smithy shape ``com.amazonaws.glue#ConfusionMatrix``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.records_count


class ConfusionMatrix(TypedDict, closed=True):
    num_true_positives: NotRequired["capo_glue.types.records_count.RecordsCount"]
    """<p>The number of matches in the data that the transform correctly found, in the confusion matrix for your transform.</p>"""
    num_false_positives: NotRequired["capo_glue.types.records_count.RecordsCount"]
    """<p>The number of nonmatches in the data that the transform incorrectly classified as a match, in the confusion matrix for your transform.</p>"""
    num_true_negatives: NotRequired["capo_glue.types.records_count.RecordsCount"]
    """<p>The number of nonmatches in the data that the transform correctly rejected, in the confusion matrix for your transform.</p>"""
    num_false_negatives: NotRequired["capo_glue.types.records_count.RecordsCount"]
    """<p>The number of matches in the data that the transform didn't find, in the confusion matrix for your transform.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ConfusionMatrix:
    out: ConfusionMatrix = {}  # type: ignore[typeddict-item]
    if data.get("NumTruePositives") is not None:
        out["num_true_positives"] = data["NumTruePositives"]
    if data.get("NumFalsePositives") is not None:
        out["num_false_positives"] = data["NumFalsePositives"]
    if data.get("NumTrueNegatives") is not None:
        out["num_true_negatives"] = data["NumTrueNegatives"]
    if data.get("NumFalseNegatives") is not None:
        out["num_false_negatives"] = data["NumFalseNegatives"]
    return out
