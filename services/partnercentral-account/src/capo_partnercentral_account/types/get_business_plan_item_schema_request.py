"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#GetBusinessPlanItemSchemaRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_identifier
    import capo_partnercentral_account.types.catalog


class GetBusinessPlanItemSchemaRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_account.types.catalog.Catalog"
    """<p>The catalog of the business plan. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>"""
    plan_identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier"
    """<p>The business plan. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetBusinessPlanItemSchemaRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    out["PlanIdentifier"] = value["plan_identifier"]
    return out


def deserialize_aws_json_1_0(data: dict) -> GetBusinessPlanItemSchemaRequest:
    out: GetBusinessPlanItemSchemaRequest = {}  # type: ignore[typeddict-item]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("PlanIdentifier") is not None:
        out["plan_identifier"] = data["PlanIdentifier"]
    else:
        out["plan_identifier"] = ""
    return out
