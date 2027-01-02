"""Generated from Smithy shape ``com.amazonaws.connectparticipant#AttachmentIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectparticipant.types.artifact_id

AttachmentIdList: TypeAlias = list[
    "capo_connectparticipant.types.artifact_id.ArtifactId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AttachmentIdList) -> list:
    return list(value)
