"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#GetBusinessPlanItemSchemaResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_arn
    import capo_partnercentral_account.types.business_plan_id
    import capo_partnercentral_account.types.business_plan_item_schema
    import capo_partnercentral_account.types.catalog


class GetBusinessPlanItemSchemaResponse(TypedDict, closed=True):
    plan_id: "capo_partnercentral_account.types.business_plan_id.BusinessPlanId"
    """<p>The ID of the business plan.</p>"""
    plan_arn: "capo_partnercentral_account.types.business_plan_arn.BusinessPlanArn"
    """<p>The Amazon Resource Name (ARN) of the business plan.</p>"""
    catalog: "capo_partnercentral_account.types.catalog.Catalog"
    """<p>The catalog of the business plan: <code>AWS</code> for production or <code>Sandbox</code> for testing.</p>"""
    schema: "capo_partnercentral_account.types.business_plan_item_schema.BusinessPlanItemSchema"
    """<p>The JSON Schema (draft-07) document that describes the <code>Detail</code> of each item type in the plan.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetBusinessPlanItemSchemaResponse) -> dict:
    out: dict = {}
    out["PlanId"] = value["plan_id"]
    out["PlanArn"] = value["plan_arn"]
    out["Catalog"] = value["catalog"]
    out["Schema"] = value["schema"]
    return out


def deserialize_aws_json_1_0(data: dict) -> GetBusinessPlanItemSchemaResponse:
    out: GetBusinessPlanItemSchemaResponse = {}  # type: ignore[typeddict-item]
    if data.get("PlanId") is not None:
        out["plan_id"] = data["PlanId"]
    else:
        out["plan_id"] = ""
    if data.get("PlanArn") is not None:
        out["plan_arn"] = data["PlanArn"]
    else:
        out["plan_arn"] = ""
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("Schema") is not None:
        out["schema"] = data["Schema"]
    else:
        out["schema"] = None
    return out
