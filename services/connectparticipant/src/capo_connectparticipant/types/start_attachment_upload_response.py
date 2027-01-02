"""Generated from Smithy shape ``com.amazonaws.connectparticipant#StartAttachmentUploadResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectparticipant.types.artifact_id
    import capo_connectparticipant.types.upload_metadata


class StartAttachmentUploadResponse(TypedDict, closed=True):
    attachment_id: NotRequired["capo_connectparticipant.types.artifact_id.ArtifactId"]
    """<p>A unique identifier for the attachment.</p>"""
    upload_metadata: NotRequired[
        "capo_connectparticipant.types.upload_metadata.UploadMetadata"
    ]
    """<p>The headers to be provided while uploading the file to the URL.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartAttachmentUploadResponse:
    out: StartAttachmentUploadResponse = {}  # type: ignore[typeddict-item]
    if data.get("AttachmentId") is not None:
        out["attachment_id"] = data["AttachmentId"]
    if data.get("UploadMetadata") is not None:
        import capo_connectparticipant.types.upload_metadata

        out["upload_metadata"] = (
            capo_connectparticipant.types.upload_metadata._deserialize_json(
                data["UploadMetadata"]
            )
        )
    return out
