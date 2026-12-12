"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#AssociationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.association_resource_identifier
    import capo_partnercentral_account.types.business_plan_id
    import capo_partnercentral_account.types.business_plan_item_id
    import capo_partnercentral_account.types.catalog
    import capo_partnercentral_account.types.date_time


class AssociationSummary(TypedDict, closed=True):
    catalog: "capo_partnercentral_account.types.catalog.Catalog"
    """<p>The catalog of the business plan: <code>AWS</code> for production or <code>Sandbox</code> for testing.</p>"""
    plan_id: "capo_partnercentral_account.types.business_plan_id.BusinessPlanId"
    """<p>The ID of the business plan that contains the item.</p>"""
    plan_item_id: (
        "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId"
    )
    """<p>The ID of the business plan item that the association links.</p>"""
    association_resource_arn: "capo_partnercentral_account.types.association_resource_identifier.AssociationResourceIdentifier"
    """<p>The Amazon Resource Name (ARN) of the associated opportunity or campaign.</p>"""
    associated_at: "capo_partnercentral_account.types.date_time.DateTime"
    """<p>The date and time of the first association between the item and the resource, in ISO 8601 format (UTC). Associating them again doesn't change this value.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: AssociationSummary) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    out["PlanId"] = value["plan_id"]
    out["PlanItemId"] = value["plan_item_id"]
    out["AssociationResourceArn"] = value["association_resource_arn"]
    import capo_partnercentral_account.types.date_time

    out["AssociatedAt"] = (
        capo_partnercentral_account.types.date_time.serialize_aws_json_1_0(
            value["associated_at"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> AssociationSummary:
    out: AssociationSummary = {}  # type: ignore[typeddict-item]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("PlanId") is not None:
        out["plan_id"] = data["PlanId"]
    else:
        out["plan_id"] = ""
    if data.get("PlanItemId") is not None:
        out["plan_item_id"] = data["PlanItemId"]
    else:
        out["plan_item_id"] = ""
    if data.get("AssociationResourceArn") is not None:
        out["association_resource_arn"] = data["AssociationResourceArn"]
    else:
        out["association_resource_arn"] = ""
    if data.get("AssociatedAt") is not None:
        import capo_partnercentral_account.types.date_time

        out["associated_at"] = (
            capo_partnercentral_account.types.date_time.deserialize_aws_json_1_0(
                data["AssociatedAt"]
            )
        )
    else:
        import datetime

        out["associated_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out
