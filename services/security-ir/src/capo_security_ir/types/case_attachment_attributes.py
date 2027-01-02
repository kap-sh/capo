"""Generated from Smithy shape ``com.amazonaws.securityir#CaseAttachmentAttributes``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_security_ir.types.attachment_id
    import capo_security_ir.types.case_attachment_status
    import capo_security_ir.types.file_name
    import capo_security_ir.types.principal_id


class CaseAttachmentAttributes(TypedDict, closed=True):
    attachment_id: "capo_security_ir.types.attachment_id.AttachmentId"
    """<p/>"""
    file_name: "capo_security_ir.types.file_name.FileName"
    """<p/>"""
    attachment_status: (
        "capo_security_ir.types.case_attachment_status.CaseAttachmentStatus"
    )
    """<p/>"""
    creator: "capo_security_ir.types.principal_id.PrincipalId"
    """<p/>"""
    created_date: "datetime.datetime"
    """<p/>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CaseAttachmentAttributes:
    out: CaseAttachmentAttributes = {}  # type: ignore[typeddict-item]
    if data.get("attachmentId") is not None:
        out["attachment_id"] = data["attachmentId"]
    else:
        out["attachment_id"] = ""
    if data.get("fileName") is not None:
        out["file_name"] = data["fileName"]
    else:
        out["file_name"] = ""
    if data.get("attachmentStatus") is not None:
        import capo_security_ir.types.case_attachment_status

        out["attachment_status"] = (
            capo_security_ir.types.case_attachment_status._deserialize_json(
                data["attachmentStatus"]
            )
        )
    else:
        import typing

        out["attachment_status"] = typing.cast(
            "capo_security_ir.types.case_attachment_status.CaseAttachmentStatus", ""
        )
    if data.get("creator") is not None:
        out["creator"] = data["creator"]
    else:
        out["creator"] = ""
    if data.get("createdDate") is not None:
        import capo_security_ir.types._prelude.timestamp

        out["created_date"] = (
            capo_security_ir.types._prelude.timestamp._deserialize_json(
                data["createdDate"]
            )
        )
    else:
        import datetime

        out["created_date"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out


def _redact_sensitive(value: CaseAttachmentAttributes) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "file_name" in value:
        out["file_name"] = "*** Sensitive Data Redacted ***"
    return out
