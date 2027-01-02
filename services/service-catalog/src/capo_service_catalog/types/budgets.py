"""Generated from Smithy shape ``com.amazonaws.servicecatalog#Budgets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.budget_detail

Budgets: TypeAlias = list["capo_service_catalog.types.budget_detail.BudgetDetail"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Budgets:
    import capo_service_catalog.types.budget_detail

    out: Budgets = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog.types.budget_detail._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> Budgets:
    import capo_service_catalog.types.budget_detail

    out: Budgets = []
    for item in data:
        if item is None:
            continue
        out.append(capo_service_catalog.types.budget_detail._deserialize_cbor(item))
    return out
