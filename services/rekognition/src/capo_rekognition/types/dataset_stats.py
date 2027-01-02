"""Generated from Smithy shape ``com.amazonaws.rekognition#DatasetStats``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.u_integer


class DatasetStats(TypedDict, closed=True):
    labeled_entries: NotRequired["capo_rekognition.types.u_integer.UInteger"]
    """<p> The total number of images in the dataset that have labels. </p>"""
    total_entries: NotRequired["capo_rekognition.types.u_integer.UInteger"]
    """<p> The total number of images in the dataset. </p>"""
    total_labels: NotRequired["capo_rekognition.types.u_integer.UInteger"]
    """<p> The total number of labels declared in the dataset. </p>"""
    error_entries: NotRequired["capo_rekognition.types.u_integer.UInteger"]
    """<p> The total number of entries that contain at least one error. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DatasetStats:
    out: DatasetStats = {}  # type: ignore[typeddict-item]
    if data.get("LabeledEntries") is not None:
        out["labeled_entries"] = data["LabeledEntries"]
    if data.get("TotalEntries") is not None:
        out["total_entries"] = data["TotalEntries"]
    if data.get("TotalLabels") is not None:
        out["total_labels"] = data["TotalLabels"]
    if data.get("ErrorEntries") is not None:
        out["error_entries"] = data["ErrorEntries"]
    return out
