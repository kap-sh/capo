"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#CreateBenefitApplicationInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.arns
    import capo_partnercentral_benefits.types.benefit_application_description
    import capo_partnercentral_benefits.types.benefit_application_name
    import capo_partnercentral_benefits.types.catalog_name
    import capo_partnercentral_benefits.types.contacts
    import capo_partnercentral_benefits.types.file_input_details
    import capo_partnercentral_benefits.types.fulfillment_types
    import capo_partnercentral_benefits.types.tags


class CreateBenefitApplicationInput(TypedDict, closed=True):
    catalog: "capo_partnercentral_benefits.types.catalog_name.CatalogName"
    """<p>The catalog identifier that specifies which benefit catalog to create the application in.</p>"""
    client_token: "str"
    """<p>A unique, case-sensitive identifier to ensure idempotent processing of the creation request.</p>"""
    name: NotRequired[
        "capo_partnercentral_benefits.types.benefit_application_name.BenefitApplicationName"
    ]
    """<p>A human-readable name for the benefit application.</p>"""
    description: NotRequired[
        "capo_partnercentral_benefits.types.benefit_application_description.BenefitApplicationDescription"
    ]
    """<p>A detailed description of the benefit application and its intended use.</p>"""
    benefit_identifier: "str"
    """<p>The unique identifier of the benefit being requested in this application.</p>"""
    fulfillment_types: NotRequired[
        "capo_partnercentral_benefits.types.fulfillment_types.FulfillmentTypes"
    ]
    """<p>The types of fulfillment requested for this benefit application (e.g., credits, access, disbursement).</p>"""
    benefit_application_details: NotRequired["object"]
    """<p>Detailed information and requirements specific to the benefit being requested.</p>"""
    tags: NotRequired["capo_partnercentral_benefits.types.tags.Tags"]
    """<p>Key-value pairs to categorize and organize the benefit application.</p>"""
    associated_resources: NotRequired["capo_partnercentral_benefits.types.arns.Arns"]
    """<p>AWS resources that are associated with this benefit application.</p>"""
    partner_contacts: NotRequired[
        "capo_partnercentral_benefits.types.contacts.Contacts"
    ]
    """<p>Contact information for partner representatives responsible for this benefit application.</p>"""
    file_details: NotRequired[
        "capo_partnercentral_benefits.types.file_input_details.FileInputDetails"
    ]
    """<p>Supporting documents and files attached to the benefit application.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CreateBenefitApplicationInput) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    out["ClientToken"] = value["client_token"]
    if "name" in value:
        out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    out["BenefitIdentifier"] = value["benefit_identifier"]
    if "fulfillment_types" in value:
        import capo_partnercentral_benefits.types.fulfillment_types

        out["FulfillmentTypes"] = (
            capo_partnercentral_benefits.types.fulfillment_types._serialize_aws_json_1_0(
                value["fulfillment_types"]
            )
        )
    if "benefit_application_details" in value:
        out["BenefitApplicationDetails"] = value["benefit_application_details"]
    if "tags" in value:
        import capo_partnercentral_benefits.types.tags

        out["Tags"] = capo_partnercentral_benefits.types.tags._serialize_aws_json_1_0(
            value["tags"]
        )
    if "associated_resources" in value:
        import capo_partnercentral_benefits.types.arns

        out["AssociatedResources"] = (
            capo_partnercentral_benefits.types.arns._serialize_aws_json_1_0(
                value["associated_resources"]
            )
        )
    if "partner_contacts" in value:
        import capo_partnercentral_benefits.types.contacts

        out["PartnerContacts"] = (
            capo_partnercentral_benefits.types.contacts._serialize_aws_json_1_0(
                value["partner_contacts"]
            )
        )
    if "file_details" in value:
        import capo_partnercentral_benefits.types.file_input_details

        out["FileDetails"] = (
            capo_partnercentral_benefits.types.file_input_details._serialize_aws_json_1_0(
                value["file_details"]
            )
        )
    return out


def _redact_sensitive(value: CreateBenefitApplicationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "partner_contacts" in value:
        import capo_partnercentral_benefits.types.contacts

        out["partner_contacts"] = (
            capo_partnercentral_benefits.types.contacts._redact_sensitive(
                value["partner_contacts"]
            )
        )
    return out
