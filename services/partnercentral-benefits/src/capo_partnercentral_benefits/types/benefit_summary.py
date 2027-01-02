"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#BenefitSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.benefit_status
    import capo_partnercentral_benefits.types.catalog_name
    import capo_partnercentral_benefits.types.fulfillment_types
    import capo_partnercentral_benefits.types.programs


class BenefitSummary(TypedDict, closed=True):
    id: NotRequired["str"]
    """<p>The unique identifier of the benefit.</p>"""
    catalog: NotRequired["capo_partnercentral_benefits.types.catalog_name.CatalogName"]
    """<p>The catalog identifier that the benefit belongs to.</p>"""
    arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the benefit.</p>"""
    name: NotRequired["str"]
    """<p>The human-readable name of the benefit.</p>"""
    description: NotRequired["str"]
    """<p>A brief description of the benefit and its purpose.</p>"""
    programs: NotRequired["capo_partnercentral_benefits.types.programs.Programs"]
    """<p>The AWS partner programs that this benefit is associated with.</p>"""
    fulfillment_types: NotRequired[
        "capo_partnercentral_benefits.types.fulfillment_types.FulfillmentTypes"
    ]
    """<p>The available fulfillment types for this benefit.</p>"""
    status: NotRequired[
        "capo_partnercentral_benefits.types.benefit_status.BenefitStatus"
    ]
    """<p>The current status of the benefit.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BenefitSummary:
    out: BenefitSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Programs") is not None:
        import capo_partnercentral_benefits.types.programs

        out["programs"] = (
            capo_partnercentral_benefits.types.programs._deserialize_aws_json_1_0(
                data["Programs"]
            )
        )
    if data.get("FulfillmentTypes") is not None:
        import capo_partnercentral_benefits.types.fulfillment_types

        out["fulfillment_types"] = (
            capo_partnercentral_benefits.types.fulfillment_types._deserialize_aws_json_1_0(
                data["FulfillmentTypes"]
            )
        )
    if data.get("Status") is not None:
        import capo_partnercentral_benefits.types.benefit_status

        out["status"] = (
            capo_partnercentral_benefits.types.benefit_status._deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    return out
