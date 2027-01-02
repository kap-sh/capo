"""Generated from Smithy shape ``com.amazonaws.rekognition#MediaAnalysisModelVersions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.string


class MediaAnalysisModelVersions(TypedDict, closed=True):
    moderation: NotRequired["capo_rekognition.types.string.String"]
    """<p>The Moderation base model version.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MediaAnalysisModelVersions:
    out: MediaAnalysisModelVersions = {}  # type: ignore[typeddict-item]
    if data.get("Moderation") is not None:
        out["moderation"] = data["Moderation"]
    return out
