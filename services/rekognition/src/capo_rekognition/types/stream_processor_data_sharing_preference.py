"""Generated from Smithy shape ``com.amazonaws.rekognition#StreamProcessorDataSharingPreference``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.boolean


class StreamProcessorDataSharingPreference(TypedDict, closed=True):
    opt_in: "capo_rekognition.types.boolean.Boolean"
    """<p> If this option is set to true, you choose to share data with Rekognition to improve model performance. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StreamProcessorDataSharingPreference) -> dict:
    out: dict = {}
    out["OptIn"] = value.get("opt_in", False)
    return out


def _deserialize_aws_json_1_1(data: dict) -> StreamProcessorDataSharingPreference:
    out: StreamProcessorDataSharingPreference = {}  # type: ignore[typeddict-item]
    if data.get("OptIn") is not None:
        out["opt_in"] = data["OptIn"]
    else:
        out["opt_in"] = False
    return out
