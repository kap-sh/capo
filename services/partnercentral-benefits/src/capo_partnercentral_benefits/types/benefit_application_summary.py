"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#BenefitApplicationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.arns
    import capo_partnercentral_benefits.types.attributes
    import capo_partnercentral_benefits.types.benefit_application_id
    import capo_partnercentral_benefits.types.benefit_application_name
    import capo_partnercentral_benefits.types.benefit_application_stage
    import capo_partnercentral_benefits.types.benefit_application_status
    import capo_partnercentral_benefits.types.benefit_id
    import capo_partnercentral_benefits.types.catalog_name
    import capo_partnercentral_benefits.types.fulfillment_types
    import capo_partnercentral_benefits.types.programs
    import capo_partnercentral_benefits.types.timestamp


class BenefitApplicationSummary(TypedDict, closed=True):
    catalog: NotRequired["capo_partnercentral_benefits.types.catalog_name.CatalogName"]
    """<p>The catalog identifier that the benefit application belongs to.</p>"""
    name: NotRequired[
        "capo_partnercentral_benefits.types.benefit_application_name.BenefitApplicationName"
    ]
    """<p>The human-readable name of the benefit application.</p>"""
    id: NotRequired[
        "capo_partnercentral_benefits.types.benefit_application_id.BenefitApplicationId"
    ]
    """<p>The unique identifier of the benefit application.</p>"""
    arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the benefit application.</p>"""
    benefit_id: NotRequired["capo_partnercentral_benefits.types.benefit_id.BenefitId"]
    """<p>The identifier of the benefit being requested in this application.</p>"""
    programs: NotRequired["capo_partnercentral_benefits.types.programs.Programs"]
    """<p>The AWS partner programs associated with this benefit application.</p>"""
    fulfillment_types: NotRequired[
        "capo_partnercentral_benefits.types.fulfillment_types.FulfillmentTypes"
    ]
    """<p>The fulfillment types requested for this benefit application.</p>"""
    status: NotRequired[
        "capo_partnercentral_benefits.types.benefit_application_status.BenefitApplicationStatus"
    ]
    """<p>The current processing status of the benefit application.</p>"""
    stage: NotRequired[
        "capo_partnercentral_benefits.types.benefit_application_stage.BenefitApplicationStage"
    ]
    """<p>The current stage in the benefit application processing workflow..</p>"""
    created_at: NotRequired["capo_partnercentral_benefits.types.timestamp.Timestamp"]
    """<p>The timestamp when the benefit application was created.</p>"""
    updated_at: NotRequired["capo_partnercentral_benefits.types.timestamp.Timestamp"]
    """<p>The timestamp when the benefit application was last updated.</p>"""
    benefit_application_details: NotRequired[
        "capo_partnercentral_benefits.types.attributes.Attributes"
    ]
    """<p>Additional attributes and metadata associated with the benefit application.</p>"""
    associated_resources: NotRequired["capo_partnercentral_benefits.types.arns.Arns"]
    """<p>AWS resources that are associated with this benefit application.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BenefitApplicationSummary:
    out: BenefitApplicationSummary = {}  # type: ignore[typeddict-item]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("BenefitId") is not None:
        out["benefit_id"] = data["BenefitId"]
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
        import capo_partnercentral_benefits.types.benefit_application_status

        out["status"] = (
            capo_partnercentral_benefits.types.benefit_application_status._deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    if data.get("Stage") is not None:
        out["stage"] = data["Stage"]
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
    if data.get("BenefitApplicationDetails") is not None:
        import capo_partnercentral_benefits.types.attributes

        out["benefit_application_details"] = (
            capo_partnercentral_benefits.types.attributes._deserialize_aws_json_1_0(
                data["BenefitApplicationDetails"]
            )
        )
    if data.get("AssociatedResources") is not None:
        import capo_partnercentral_benefits.types.arns

        out["associated_resources"] = (
            capo_partnercentral_benefits.types.arns._deserialize_aws_json_1_0(
                data["AssociatedResources"]
            )
        )
    return out
