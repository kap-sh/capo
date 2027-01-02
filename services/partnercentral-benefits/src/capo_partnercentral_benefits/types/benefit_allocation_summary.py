"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#BenefitAllocationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.benefit_allocation_id
    import capo_partnercentral_benefits.types.benefit_allocation_name
    import capo_partnercentral_benefits.types.benefit_allocation_status
    import capo_partnercentral_benefits.types.benefit_application_id
    import capo_partnercentral_benefits.types.benefit_id
    import capo_partnercentral_benefits.types.benefit_ids
    import capo_partnercentral_benefits.types.catalog_name
    import capo_partnercentral_benefits.types.fulfillment_types
    import capo_partnercentral_benefits.types.timestamp


class BenefitAllocationSummary(TypedDict, closed=True):
    id: NotRequired[
        "capo_partnercentral_benefits.types.benefit_allocation_id.BenefitAllocationId"
    ]
    """<p>The unique identifier of the benefit allocation.</p>"""
    catalog: NotRequired["capo_partnercentral_benefits.types.catalog_name.CatalogName"]
    """<p>The catalog identifier that the benefit allocation belongs to.</p>"""
    arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the benefit allocation.</p>"""
    status: NotRequired[
        "capo_partnercentral_benefits.types.benefit_allocation_status.BenefitAllocationStatus"
    ]
    """<p>The current status of the benefit allocation.</p>"""
    status_reason: NotRequired["str"]
    """<p>Additional information explaining the current status of the benefit allocation.</p>"""
    name: NotRequired[
        "capo_partnercentral_benefits.types.benefit_allocation_name.BenefitAllocationName"
    ]
    """<p>The human-readable name of the benefit allocation.</p>"""
    benefit_id: NotRequired["capo_partnercentral_benefits.types.benefit_id.BenefitId"]
    """<p>The identifier of the benefit that this allocation is based on.</p>"""
    benefit_application_id: NotRequired[
        "capo_partnercentral_benefits.types.benefit_application_id.BenefitApplicationId"
    ]
    """<p>The identifier of the benefit application that resulted in this allocation.</p>"""
    fulfillment_types: NotRequired[
        "capo_partnercentral_benefits.types.fulfillment_types.FulfillmentTypes"
    ]
    """<p>The fulfillment types used for this benefit allocation.</p>"""
    created_at: NotRequired["capo_partnercentral_benefits.types.timestamp.Timestamp"]
    """<p>The timestamp when the benefit allocation was created.</p>"""
    expires_at: NotRequired["capo_partnercentral_benefits.types.timestamp.Timestamp"]
    """<p>The timestamp when the benefit allocation expires.</p>"""
    applicable_benefit_ids: NotRequired[
        "capo_partnercentral_benefits.types.benefit_ids.BenefitIds"
    ]
    """<p>The identifiers of the benefits applicable for this allocation.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BenefitAllocationSummary:
    out: BenefitAllocationSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Status") is not None:
        import capo_partnercentral_benefits.types.benefit_allocation_status

        out["status"] = (
            capo_partnercentral_benefits.types.benefit_allocation_status._deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    if data.get("StatusReason") is not None:
        out["status_reason"] = data["StatusReason"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("BenefitId") is not None:
        out["benefit_id"] = data["BenefitId"]
    if data.get("BenefitApplicationId") is not None:
        out["benefit_application_id"] = data["BenefitApplicationId"]
    if data.get("FulfillmentTypes") is not None:
        import capo_partnercentral_benefits.types.fulfillment_types

        out["fulfillment_types"] = (
            capo_partnercentral_benefits.types.fulfillment_types._deserialize_aws_json_1_0(
                data["FulfillmentTypes"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_partnercentral_benefits.types.timestamp

        out["created_at"] = (
            capo_partnercentral_benefits.types.timestamp._deserialize_aws_json_1_0(
                data["CreatedAt"]
            )
        )
    if data.get("ExpiresAt") is not None:
        import capo_partnercentral_benefits.types.timestamp

        out["expires_at"] = (
            capo_partnercentral_benefits.types.timestamp._deserialize_aws_json_1_0(
                data["ExpiresAt"]
            )
        )
    if data.get("ApplicableBenefitIds") is not None:
        import capo_partnercentral_benefits.types.benefit_ids

        out["applicable_benefit_ids"] = (
            capo_partnercentral_benefits.types.benefit_ids._deserialize_aws_json_1_0(
                data["ApplicableBenefitIds"]
            )
        )
    return out
