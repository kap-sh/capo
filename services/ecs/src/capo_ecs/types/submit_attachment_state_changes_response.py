"""Generated from Smithy shape ``com.amazonaws.ecs#SubmitAttachmentStateChangesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.string


class SubmitAttachmentStateChangesResponse(TypedDict, closed=True):
    acknowledgment: NotRequired["capo_ecs.types.string.String"]
    """<p>Acknowledgement of the state change.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SubmitAttachmentStateChangesResponse:
    out: SubmitAttachmentStateChangesResponse = {}  # type: ignore[typeddict-item]
    if data.get("acknowledgment") is not None:
        out["acknowledgment"] = data["acknowledgment"]
    return out
