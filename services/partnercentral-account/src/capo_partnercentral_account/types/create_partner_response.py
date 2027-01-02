"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#CreatePartnerResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_partnercentral_account.errors import DeserializationError

if TYPE_CHECKING:
    import capo_partnercentral_account.types.alliance_lead_contact
    import capo_partnercentral_account.types.catalog
    import capo_partnercentral_account.types.date_time
    import capo_partnercentral_account.types.partner_arn
    import capo_partnercentral_account.types.partner_domain_list
    import capo_partnercentral_account.types.partner_id
    import capo_partnercentral_account.types.partner_profile
    import capo_partnercentral_account.types.sensitive_unicode_string


class CreatePartnerResponse(TypedDict, closed=True):
    catalog: "capo_partnercentral_account.types.catalog.Catalog"
    """<p>The catalog identifier where the partner account was created.</p>"""
    arn: "capo_partnercentral_account.types.partner_arn.PartnerArn"
    """<p>The Amazon Resource Name (ARN) of the created partner account.</p>"""
    id: "capo_partnercentral_account.types.partner_id.PartnerId"
    """<p>The unique identifier of the created partner account.</p>"""
    legal_name: "capo_partnercentral_account.types.sensitive_unicode_string.SensitiveUnicodeString"
    """<p>The legal name of the partner organization.</p>"""
    created_at: "capo_partnercentral_account.types.date_time.DateTime"
    """<p>The timestamp when the partner account was created.</p>"""
    profile: "capo_partnercentral_account.types.partner_profile.PartnerProfile"
    """<p>The partner profile information including display name, description, and other public details.</p>"""
    aws_training_certification_email_domains: NotRequired[
        "capo_partnercentral_account.types.partner_domain_list.PartnerDomainList"
    ]
    """<p>The list of verified email domains associated with AWS training and certification credentials for the partner organization.</p>"""
    alliance_lead_contact: (
        "capo_partnercentral_account.types.alliance_lead_contact.AllianceLeadContact"
    )
    """<p>The alliance lead contact information for the partner account.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreatePartnerResponse:
    out: CreatePartnerResponse = {}  # type: ignore[typeddict-item]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("LegalName") is not None:
        out["legal_name"] = data["LegalName"]
    else:
        out["legal_name"] = ""
    if data.get("CreatedAt") is not None:
        import capo_partnercentral_account.types.date_time

        out["created_at"] = (
            capo_partnercentral_account.types.date_time._deserialize_aws_json_1_0(
                data["CreatedAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("Profile") is not None:
        import capo_partnercentral_account.types.partner_profile

        out["profile"] = (
            capo_partnercentral_account.types.partner_profile._deserialize_aws_json_1_0(
                data["Profile"]
            )
        )
    else:
        raise DeserializationError("CreatePartnerResponse.profile required")
    if data.get("AwsTrainingCertificationEmailDomains") is not None:
        import capo_partnercentral_account.types.partner_domain_list

        out["aws_training_certification_email_domains"] = (
            capo_partnercentral_account.types.partner_domain_list._deserialize_aws_json_1_0(
                data["AwsTrainingCertificationEmailDomains"]
            )
        )
    if data.get("AllianceLeadContact") is not None:
        import capo_partnercentral_account.types.alliance_lead_contact

        out["alliance_lead_contact"] = (
            capo_partnercentral_account.types.alliance_lead_contact._deserialize_aws_json_1_0(
                data["AllianceLeadContact"]
            )
        )
    else:
        raise DeserializationError(
            "CreatePartnerResponse.alliance_lead_contact required"
        )
    return out


def _redact_sensitive(value: CreatePartnerResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "legal_name" in value:
        out["legal_name"] = "*** Sensitive Data Redacted ***"
    if "alliance_lead_contact" in value:
        import capo_partnercentral_account.types.alliance_lead_contact

        out["alliance_lead_contact"] = (
            capo_partnercentral_account.types.alliance_lead_contact._redact_sensitive(
                value["alliance_lead_contact"]
            )
        )
    return out
