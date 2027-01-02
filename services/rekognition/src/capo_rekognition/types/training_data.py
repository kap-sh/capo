"""Generated from Smithy shape ``com.amazonaws.rekognition#TrainingData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.assets


class TrainingData(TypedDict, closed=True):
    assets: NotRequired["capo_rekognition.types.assets.Assets"]
    """<p>A manifest file that contains references to the training images and ground-truth annotations.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TrainingData) -> dict:
    out: dict = {}
    if "assets" in value:
        import capo_rekognition.types.assets

        out["Assets"] = capo_rekognition.types.assets._serialize_aws_json_1_1(
            value["assets"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> TrainingData:
    out: TrainingData = {}  # type: ignore[typeddict-item]
    if data.get("Assets") is not None:
        import capo_rekognition.types.assets

        out["assets"] = capo_rekognition.types.assets._deserialize_aws_json_1_1(
            data["Assets"]
        )
    return out
