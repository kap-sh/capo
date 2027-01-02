"""Generated from Smithy shape ``com.amazonaws.servicecatalog#DisassociateBudgetFromResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.budget_name
    import capo_service_catalog.types.id


class DisassociateBudgetFromResourceInput(TypedDict, closed=True):
    budget_name: "capo_service_catalog.types.budget_name.BudgetName"
    """<p>The name of the budget you want to disassociate.</p>"""
    resource_id: "capo_service_catalog.types.id.Id"
    """<p>The resource identifier you want to disassociate from. Either a portfolio-id or a product-id.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DisassociateBudgetFromResourceInput) -> dict:
    out: dict = {}
    out["BudgetName"] = value["budget_name"]
    out["ResourceId"] = value["resource_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DisassociateBudgetFromResourceInput) -> dict:
    out: dict = {}
    out["BudgetName"] = value["budget_name"]
    out["ResourceId"] = value["resource_id"]
    return out
