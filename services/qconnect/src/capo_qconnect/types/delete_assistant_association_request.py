"""Generated from Smithy shape ``com.amazonaws.qconnect#DeleteAssistantAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.uuid_or_arn


class DeleteAssistantAssociationRequest(TypedDict, closed=True):
    assistant_association_id: "capo_qconnect.types.uuid_or_arn.UuidOrArn"
    """<p>The identifier of the assistant association. Can be either the ID or the ARN. URLs cannot contain the ARN.</p>"""
    assistant_id: "capo_qconnect.types.uuid_or_arn.UuidOrArn"
    """<p>The identifier of the Amazon Q in Connect assistant. Can be either the ID or the ARN. URLs cannot contain the ARN.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteAssistantAssociationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteAssistantAssociationRequest:
    out: DeleteAssistantAssociationRequest = {}  # type: ignore[typeddict-item]
    if data.get("assistantAssociationId") is not None:
        out["assistant_association_id"] = data["assistantAssociationId"]
    else:
        out["assistant_association_id"] = ""
    if data.get("assistantId") is not None:
        out["assistant_id"] = data["assistantId"]
    else:
        out["assistant_id"] = ""
    return out
