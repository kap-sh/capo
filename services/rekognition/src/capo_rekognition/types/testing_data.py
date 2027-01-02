"""Generated from Smithy shape ``com.amazonaws.rekognition#TestingData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.assets
    import capo_rekognition.types.boolean


class TestingData(TypedDict, closed=True):
    assets: NotRequired["capo_rekognition.types.assets.Assets"]
    """<p>The assets used for testing.</p>"""
    auto_create: "capo_rekognition.types.boolean.Boolean"
    """<p>If specified, Rekognition splits training dataset to create a test dataset for the training job.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TestingData) -> dict:
    out: dict = {}
    if "assets" in value:
        import capo_rekognition.types.assets

        out["Assets"] = capo_rekognition.types.assets._serialize_aws_json_1_1(
            value["assets"]
        )
    out["AutoCreate"] = value.get("auto_create", False)
    return out


def _deserialize_aws_json_1_1(data: dict) -> TestingData:
    out: TestingData = {}  # type: ignore[typeddict-item]
    if data.get("Assets") is not None:
        import capo_rekognition.types.assets

        out["assets"] = capo_rekognition.types.assets._deserialize_aws_json_1_1(
            data["Assets"]
        )
    if data.get("AutoCreate") is not None:
        out["auto_create"] = data["AutoCreate"]
    else:
        out["auto_create"] = False
    return out
