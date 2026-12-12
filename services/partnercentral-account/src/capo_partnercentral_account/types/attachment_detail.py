"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#AttachmentDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.attachment_size
    import capo_partnercentral_account.types.attachment_source
    import capo_partnercentral_account.types.business_plan_item_id
    import capo_partnercentral_account.types.content_type
    import capo_partnercentral_account.types.date_time
    import capo_partnercentral_account.types.file_name


class AttachmentDetail(TypedDict, closed=True):
    file_name: "capo_partnercentral_account.types.file_name.FileName"
    """<p>The file name of the attachment, which identifies it in the plan.</p>"""
    source: "capo_partnercentral_account.types.attachment_source.AttachmentSource"
    """<p>Indicates who added the attachment: you (<code>PARTNER</code>) or AWS (<code>AWS</code>).</p>"""
    plan_item_id: NotRequired[
        "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId"
    ]
    """<p>The ID of the business plan item that the attachment relates to. The response doesn't include this field if the attachment relates to the whole plan.</p>"""
    size_bytes: NotRequired[
        "capo_partnercentral_account.types.attachment_size.AttachmentSize"
    ]
    """<p>The size of the file, in bytes.</p>"""
    content_type: NotRequired[
        "capo_partnercentral_account.types.content_type.ContentType"
    ]
    """<p>The media type of the file, detected when the file was scanned.</p>"""
    created_at: "capo_partnercentral_account.types.date_time.DateTime"
    """<p>The date and time when the attachment was added or last replaced, in ISO 8601 format (UTC).</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: AttachmentDetail) -> dict:
    out: dict = {}
    out["FileName"] = value["file_name"]
    import capo_partnercentral_account.types.attachment_source

    out["Source"] = (
        capo_partnercentral_account.types.attachment_source.serialize_aws_json_1_0(
            value["source"]
        )
    )
    if "plan_item_id" in value:
        out["PlanItemId"] = value["plan_item_id"]
    if "size_bytes" in value:
        out["SizeBytes"] = value["size_bytes"]
    if "content_type" in value:
        out["ContentType"] = value["content_type"]
    import capo_partnercentral_account.types.date_time

    out["CreatedAt"] = (
        capo_partnercentral_account.types.date_time.serialize_aws_json_1_0(
            value["created_at"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> AttachmentDetail:
    out: AttachmentDetail = {}  # type: ignore[typeddict-item]
    if data.get("FileName") is not None:
        out["file_name"] = data["FileName"]
    else:
        out["file_name"] = ""
    if data.get("Source") is not None:
        import capo_partnercentral_account.types.attachment_source

        out["source"] = (
            capo_partnercentral_account.types.attachment_source.deserialize_aws_json_1_0(
                data["Source"]
            )
        )
    else:
        import typing

        out["source"] = typing.cast(
            "capo_partnercentral_account.types.attachment_source.AttachmentSource", ""
        )
    if data.get("PlanItemId") is not None:
        out["plan_item_id"] = data["PlanItemId"]
    if data.get("SizeBytes") is not None:
        out["size_bytes"] = data["SizeBytes"]
    if data.get("ContentType") is not None:
        out["content_type"] = data["ContentType"]
    if data.get("CreatedAt") is not None:
        import capo_partnercentral_account.types.date_time

        out["created_at"] = (
            capo_partnercentral_account.types.date_time.deserialize_aws_json_1_0(
                data["CreatedAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
