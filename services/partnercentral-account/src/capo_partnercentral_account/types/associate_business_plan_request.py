"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#AssociateBusinessPlanRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.association_resource_identifier
    import capo_partnercentral_account.types.business_plan_identifier
    import capo_partnercentral_account.types.business_plan_item_id
    import capo_partnercentral_account.types.catalog


class AssociateBusinessPlanRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_account.types.catalog.Catalog"
    """<p>The catalog of the business plan. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>"""
    plan_identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier"
    """<p>The business plan. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>"""
    plan_item_id: (
        "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId"
    )
    """<p>The ID of the business plan item to link.</p>"""
    association_resource_identifier: "capo_partnercentral_account.types.association_resource_identifier.AssociationResourceIdentifier"
    """<p>The Amazon Resource Name (ARN) of the opportunity or campaign to link to the item. Its catalog must match <code>Catalog</code>.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: AssociateBusinessPlanRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    out["PlanIdentifier"] = value["plan_identifier"]
    out["PlanItemId"] = value["plan_item_id"]
    out["AssociationResourceIdentifier"] = value["association_resource_identifier"]
    return out


def deserialize_aws_json_1_0(data: dict) -> AssociateBusinessPlanRequest:
    out: AssociateBusinessPlanRequest = {}  # type: ignore[typeddict-item]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("PlanIdentifier") is not None:
        out["plan_identifier"] = data["PlanIdentifier"]
    else:
        out["plan_identifier"] = ""
    if data.get("PlanItemId") is not None:
        out["plan_item_id"] = data["PlanItemId"]
    else:
        out["plan_item_id"] = ""
    if data.get("AssociationResourceIdentifier") is not None:
        out["association_resource_identifier"] = data["AssociationResourceIdentifier"]
    else:
        out["association_resource_identifier"] = ""
    return out
