"""Generated from Smithy shape ``com.amazonaws.rekognition#DatasetLabelDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.dataset_label
    import capo_rekognition.types.dataset_label_stats


class DatasetLabelDescription(TypedDict, closed=True):
    label_name: NotRequired["capo_rekognition.types.dataset_label.DatasetLabel"]
    """<p> The name of the label. </p>"""
    label_stats: NotRequired[
        "capo_rekognition.types.dataset_label_stats.DatasetLabelStats"
    ]
    """<p> Statistics about the label. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DatasetLabelDescription:
    out: DatasetLabelDescription = {}  # type: ignore[typeddict-item]
    if data.get("LabelName") is not None:
        out["label_name"] = data["LabelName"]
    if data.get("LabelStats") is not None:
        import capo_rekognition.types.dataset_label_stats

        out["label_stats"] = (
            capo_rekognition.types.dataset_label_stats._deserialize_aws_json_1_1(
                data["LabelStats"]
            )
        )
    return out
