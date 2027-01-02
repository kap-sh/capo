"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#GetBenefitAllocationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.benefit_allocation_arn
    import capo_partnercentral_benefits.types.benefit_allocation_id
    import capo_partnercentral_benefits.types.benefit_allocation_status
    import capo_partnercentral_benefits.types.benefit_application_id
    import capo_partnercentral_benefits.types.benefit_id
    import capo_partnercentral_benefits.types.benefit_identifiers
    import capo_partnercentral_benefits.types.catalog_name
    import capo_partnercentral_benefits.types.fulfillment_details
    import capo_partnercentral_benefits.types.fulfillment_type
    import capo_partnercentral_benefits.types.timestamp


class GetBenefitAllocationOutput(TypedDict, closed=True):
    id: NotRequired[
        "capo_partnercentral_benefits.types.benefit_allocation_id.BenefitAllocationId"
    ]
    """<p>The unique identifier of the benefit allocation.</p>"""
    catalog: NotRequired["capo_partnercentral_benefits.types.catalog_name.CatalogName"]
    """<p>The catalog identifier that the benefit allocation belongs to.</p>"""
    arn: NotRequired[
        "capo_partnercentral_benefits.types.benefit_allocation_arn.BenefitAllocationArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the benefit allocation.</p>"""
    name: NotRequired["str"]
    """<p>The human-readable name of the benefit allocation.</p>"""
    description: NotRequired["str"]
    """<p>A detailed description of the benefit allocation.</p>"""
    status: NotRequired[
        "capo_partnercentral_benefits.types.benefit_allocation_status.BenefitAllocationStatus"
    ]
    """<p>The current status of the benefit allocation (e.g., active, expired, consumed).</p>"""
    status_reason: NotRequired["str"]
    """<p>Additional information explaining the current status of the benefit allocation.</p>"""
    benefit_application_id: NotRequired[
        "capo_partnercentral_benefits.types.benefit_application_id.BenefitApplicationId"
    ]
    """<p>The identifier of the benefit application that resulted in this allocation.</p>"""
    benefit_id: NotRequired["capo_partnercentral_benefits.types.benefit_id.BenefitId"]
    """<p>The identifier of the benefit that this allocation is based on.</p>"""
    fulfillment_type: NotRequired[
        "capo_partnercentral_benefits.types.fulfillment_type.FulfillmentType"
    ]
    """<p>The fulfillment type used for this benefit allocation.</p>"""
    applicable_benefit_ids: NotRequired[
        "capo_partnercentral_benefits.types.benefit_identifiers.BenefitIdentifiers"
    ]
    """<p>A list of benefit identifiers that this allocation can be applied to.</p>"""
    fulfillment_detail: NotRequired[
        "capo_partnercentral_benefits.types.fulfillment_details.FulfillmentDetails"
    ]
    """<p>Detailed information about how the benefit allocation is fulfilled.</p>"""
    created_at: NotRequired["capo_partnercentral_benefits.types.timestamp.Timestamp"]
    """<p>The timestamp when the benefit allocation was created.</p>"""
    updated_at: NotRequired["capo_partnercentral_benefits.types.timestamp.Timestamp"]
    """<p>The timestamp when the benefit allocation was last updated.</p>"""
    starts_at: NotRequired["capo_partnercentral_benefits.types.timestamp.Timestamp"]
    """<p>The timestamp when the benefit allocation becomes active and usable.</p>"""
    expires_at: NotRequired["capo_partnercentral_benefits.types.timestamp.Timestamp"]
    """<p>The timestamp when the benefit allocation expires and is no longer usable.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetBenefitAllocationOutput:
    out: GetBenefitAllocationOutput = {}  # type: ignore[typeddict-item]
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
    if data.get("Status") is not None:
        import capo_partnercentral_benefits.types.benefit_allocation_status

        out["status"] = (
            capo_partnercentral_benefits.types.benefit_allocation_status._deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    if data.get("StatusReason") is not None:
        out["status_reason"] = data["StatusReason"]
    if data.get("BenefitApplicationId") is not None:
        out["benefit_application_id"] = data["BenefitApplicationId"]
    if data.get("BenefitId") is not None:
        out["benefit_id"] = data["BenefitId"]
    if data.get("FulfillmentType") is not None:
        import capo_partnercentral_benefits.types.fulfillment_type

        out["fulfillment_type"] = (
            capo_partnercentral_benefits.types.fulfillment_type._deserialize_aws_json_1_0(
                data["FulfillmentType"]
            )
        )
    if data.get("ApplicableBenefitIds") is not None:
        import capo_partnercentral_benefits.types.benefit_identifiers

        out["applicable_benefit_ids"] = (
            capo_partnercentral_benefits.types.benefit_identifiers._deserialize_aws_json_1_0(
                data["ApplicableBenefitIds"]
            )
        )
    if data.get("FulfillmentDetail") is not None:
        import capo_partnercentral_benefits.types.fulfillment_details

        out["fulfillment_detail"] = (
            capo_partnercentral_benefits.types.fulfillment_details._deserialize_aws_json_1_0(
                data["FulfillmentDetail"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_partnercentral_benefits.types.timestamp

        out["created_at"] = (
            capo_partnercentral_benefits.types.timestamp._deserialize_aws_json_1_0(
                data["CreatedAt"]
            )
        )
    if data.get("UpdatedAt") is not None:
        import capo_partnercentral_benefits.types.timestamp

        out["updated_at"] = (
            capo_partnercentral_benefits.types.timestamp._deserialize_aws_json_1_0(
                data["UpdatedAt"]
            )
        )
    if data.get("StartsAt") is not None:
        import capo_partnercentral_benefits.types.timestamp

        out["starts_at"] = (
            capo_partnercentral_benefits.types.timestamp._deserialize_aws_json_1_0(
                data["StartsAt"]
            )
        )
    if data.get("ExpiresAt") is not None:
        import capo_partnercentral_benefits.types.timestamp

        out["expires_at"] = (
            capo_partnercentral_benefits.types.timestamp._deserialize_aws_json_1_0(
                data["ExpiresAt"]
            )
        )
    return out
