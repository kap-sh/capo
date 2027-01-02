"""Generated from Smithy shape ``com.amazonaws.artifact#InquiryDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_artifact.types.input_source
    import capo_artifact.types.inquiry_id
    import capo_artifact.types.inquiry_status
    import capo_artifact.types.inquiry_status_message
    import capo_artifact.types.inquiry_support_mode
    import capo_artifact.types.timestamp_attribute


class InquiryDetail(TypedDict, closed=True):
    arn: "str"
    """<p>ARN of the compliance inquiry resource.</p>"""
    name: "str"
    """<p>Title of the inquiry.</p>"""
    id: "capo_artifact.types.inquiry_id.InquiryId"
    """<p>Unique resource ID for the compliance inquiry.</p>"""
    status: "capo_artifact.types.inquiry_status.InquiryStatus"
    """<p>Current processing status of the inquiry.</p>"""
    status_message: "capo_artifact.types.inquiry_status_message.InquiryStatusMessage"
    """<p>Status message providing additional context.</p>"""
    input_source: "capo_artifact.types.input_source.InputSource"
    """<p>Type of inquiry content (text or file).</p>"""
    created_at: "capo_artifact.types.timestamp_attribute.TimestampAttribute"
    """<p>Timestamp indicating when the resource was created.</p>"""
    updated_at: NotRequired[
        "capo_artifact.types.timestamp_attribute.TimestampAttribute"
    ]
    """<p>Timestamp indicating when the resource was last modified.</p>"""
    support_mode: NotRequired[
        "capo_artifact.types.inquiry_support_mode.InquirySupportMode"
    ]
    """<p>Support mode for this inquiry. AI_ONLY provides AI-generated responses.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InquiryDetail:
    out: InquiryDetail = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("status") is not None:
        import capo_artifact.types.inquiry_status

        out["status"] = capo_artifact.types.inquiry_status._deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_artifact.types.inquiry_status.InquiryStatus", ""
        )
    if data.get("statusMessage") is not None:
        import capo_artifact.types.inquiry_status_message

        out["status_message"] = (
            capo_artifact.types.inquiry_status_message._deserialize_json(
                data["statusMessage"]
            )
        )
    else:
        import typing

        out["status_message"] = typing.cast(
            "capo_artifact.types.inquiry_status_message.InquiryStatusMessage", ""
        )
    if data.get("inputSource") is not None:
        import capo_artifact.types.input_source

        out["input_source"] = capo_artifact.types.input_source._deserialize_json(
            data["inputSource"]
        )
    else:
        import typing

        out["input_source"] = typing.cast(
            "capo_artifact.types.input_source.InputSource", ""
        )
    if data.get("createdAt") is not None:
        import capo_artifact.types.timestamp_attribute

        out["created_at"] = capo_artifact.types.timestamp_attribute._deserialize_json(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_artifact.types.timestamp_attribute

        out["updated_at"] = capo_artifact.types.timestamp_attribute._deserialize_json(
            data["updatedAt"]
        )
    if data.get("supportMode") is not None:
        import capo_artifact.types.inquiry_support_mode

        out["support_mode"] = (
            capo_artifact.types.inquiry_support_mode._deserialize_json(
                data["supportMode"]
            )
        )
    return out
