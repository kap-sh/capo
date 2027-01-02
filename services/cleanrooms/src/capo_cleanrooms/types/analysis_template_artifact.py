"""Generated from Smithy shape ``com.amazonaws.cleanrooms#AnalysisTemplateArtifact``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cleanrooms.types.s3_location


class AnalysisTemplateArtifact(TypedDict, closed=True):
    location: "capo_cleanrooms.types.s3_location.S3Location"
    """<p> The artifact location.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnalysisTemplateArtifact) -> dict:
    out: dict = {}
    import capo_cleanrooms.types.s3_location

    out["location"] = capo_cleanrooms.types.s3_location._serialize_json(
        value["location"]
    )
    return out


def _deserialize_json(data: dict) -> AnalysisTemplateArtifact:
    out: AnalysisTemplateArtifact = {}  # type: ignore[typeddict-item]
    if data.get("location") is not None:
        import capo_cleanrooms.types.s3_location

        out["location"] = capo_cleanrooms.types.s3_location._deserialize_json(
            data["location"]
        )
    else:
        raise DeserializationError("AnalysisTemplateArtifact.location required")
    return out
