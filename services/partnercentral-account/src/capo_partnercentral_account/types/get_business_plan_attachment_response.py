"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#GetBusinessPlanAttachmentResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_partnercentral_account.errors import DeserializationError

if TYPE_CHECKING:
    import capo_partnercentral_account.types.attachment_detail
    import capo_partnercentral_account.types.attachment_download_url
    import capo_partnercentral_account.types.business_plan_arn
    import capo_partnercentral_account.types.business_plan_id
    import capo_partnercentral_account.types.catalog


class GetBusinessPlanAttachmentResponse(TypedDict, closed=True):
    id: "capo_partnercentral_account.types.business_plan_id.BusinessPlanId"
    """<p>The ID of the business plan.</p>"""
    arn: "capo_partnercentral_account.types.business_plan_arn.BusinessPlanArn"
    """<p>The Amazon Resource Name (ARN) of the business plan.</p>"""
    catalog: "capo_partnercentral_account.types.catalog.Catalog"
    """<p>The catalog of the business plan: <code>AWS</code> for production or <code>Sandbox</code> for testing.</p>"""
    attachment: "capo_partnercentral_account.types.attachment_detail.AttachmentDetail"
    """<p>The details of the attachment.</p>"""
    download_url: "capo_partnercentral_account.types.attachment_download_url.AttachmentDownloadUrl"
    """<p>A presigned URL that you can use to download the file. The URL expires after 15 minutes. To get a new URL, call <code>GetBusinessPlanAttachment</code> again.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetBusinessPlanAttachmentResponse) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Arn"] = value["arn"]
    out["Catalog"] = value["catalog"]
    import capo_partnercentral_account.types.attachment_detail

    out["Attachment"] = (
        capo_partnercentral_account.types.attachment_detail.serialize_aws_json_1_0(
            value["attachment"]
        )
    )
    out["DownloadUrl"] = value["download_url"]
    return out


def deserialize_aws_json_1_0(data: dict) -> GetBusinessPlanAttachmentResponse:
    out: GetBusinessPlanAttachmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("Attachment") is not None:
        import capo_partnercentral_account.types.attachment_detail

        out["attachment"] = (
            capo_partnercentral_account.types.attachment_detail.deserialize_aws_json_1_0(
                data["Attachment"]
            )
        )
    else:
        raise DeserializationError(
            "GetBusinessPlanAttachmentResponse.attachment required"
        )
    if data.get("DownloadUrl") is not None:
        out["download_url"] = data["DownloadUrl"]
    else:
        out["download_url"] = ""
    return out


def redact_sensitive(value: GetBusinessPlanAttachmentResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "download_url" in value:
        out["download_url"] = "*** Sensitive Data Redacted ***"
    return out
