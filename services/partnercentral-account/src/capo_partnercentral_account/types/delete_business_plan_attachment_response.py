"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#DeleteBusinessPlanAttachmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_partnercentral_account.errors import DeserializationError

if TYPE_CHECKING:
    import capo_partnercentral_account.types.attachment_summary
    import capo_partnercentral_account.types.business_plan_arn
    import capo_partnercentral_account.types.business_plan_id
    import capo_partnercentral_account.types.catalog


class DeleteBusinessPlanAttachmentResponse(TypedDict, closed=True):
    id: "capo_partnercentral_account.types.business_plan_id.BusinessPlanId"
    """<p>The ID of the business plan.</p>"""
    arn: "capo_partnercentral_account.types.business_plan_arn.BusinessPlanArn"
    """<p>The Amazon Resource Name (ARN) of the business plan.</p>"""
    catalog: "capo_partnercentral_account.types.catalog.Catalog"
    """<p>The catalog of the business plan: <code>AWS</code> for production or <code>Sandbox</code> for testing.</p>"""
    attachment: "capo_partnercentral_account.types.attachment_summary.AttachmentSummary"
    """<p>The details of the deleted attachment.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: DeleteBusinessPlanAttachmentResponse) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Arn"] = value["arn"]
    out["Catalog"] = value["catalog"]
    import capo_partnercentral_account.types.attachment_summary

    out["Attachment"] = (
        capo_partnercentral_account.types.attachment_summary.serialize_aws_json_1_0(
            value["attachment"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> DeleteBusinessPlanAttachmentResponse:
    out: DeleteBusinessPlanAttachmentResponse = {}  # type: ignore[typeddict-item]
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
        import capo_partnercentral_account.types.attachment_summary

        out["attachment"] = (
            capo_partnercentral_account.types.attachment_summary.deserialize_aws_json_1_0(
                data["Attachment"]
            )
        )
    else:
        raise DeserializationError(
            "DeleteBusinessPlanAttachmentResponse.attachment required"
        )
    return out
