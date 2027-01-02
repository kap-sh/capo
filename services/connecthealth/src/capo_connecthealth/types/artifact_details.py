"""Generated from Smithy shape ``com.amazonaws.connecthealth#ArtifactDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connecthealth.types.error_message
    import capo_connecthealth.types.post_stream_artifact_generation_status
    import capo_connecthealth.types.uri


class ArtifactDetails(TypedDict, closed=True):
    output_location: NotRequired["capo_connecthealth.types.uri.Uri"]
    """<p/>"""
    status: NotRequired[
        "capo_connecthealth.types.post_stream_artifact_generation_status.PostStreamArtifactGenerationStatus"
    ]
    """<p>The generation status of the artifact</p>"""
    failure_reason: NotRequired["capo_connecthealth.types.error_message.ErrorMessage"]
    """<p>The reason for failure if the artifact generation failed</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ArtifactDetails:
    out: ArtifactDetails = {}  # type: ignore[typeddict-item]
    if data.get("outputLocation") is not None:
        out["output_location"] = data["outputLocation"]
    if data.get("status") is not None:
        import capo_connecthealth.types.post_stream_artifact_generation_status

        out["status"] = (
            capo_connecthealth.types.post_stream_artifact_generation_status._deserialize_json(
                data["status"]
            )
        )
    if data.get("failureReason") is not None:
        out["failure_reason"] = data["failureReason"]
    return out
