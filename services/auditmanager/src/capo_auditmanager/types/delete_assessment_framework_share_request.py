"""Generated from Smithy shape ``com.amazonaws.auditmanager#DeleteAssessmentFrameworkShareRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.share_request_type
    import capo_auditmanager.types.uuid


class DeleteAssessmentFrameworkShareRequest(TypedDict, closed=True):
    request_id: "capo_auditmanager.types.uuid.UUID"
    """<p>The unique identifier for the share request to be deleted.</p>"""
    request_type: "capo_auditmanager.types.share_request_type.ShareRequestType"
    """<p>Specifies whether the share request is a sent request or a received request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteAssessmentFrameworkShareRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteAssessmentFrameworkShareRequest:
    out: DeleteAssessmentFrameworkShareRequest = {}  # type: ignore[typeddict-item]
    if data.get("requestId") is not None:
        out["request_id"] = data["requestId"]
    else:
        out["request_id"] = ""
    if data.get("requestType") is not None:
        import capo_auditmanager.types.share_request_type

        out["request_type"] = (
            capo_auditmanager.types.share_request_type.deserialize_json(
                data["requestType"]
            )
        )
    else:
        import typing

        out["request_type"] = typing.cast(
            "capo_auditmanager.types.share_request_type.ShareRequestType", ""
        )
    return out
