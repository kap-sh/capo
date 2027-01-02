"""Generated from Smithy shape ``com.amazonaws.invoicing#ProcurementPortalSuppliers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_invoicing.types.procurement_portal_supplier

ProcurementPortalSuppliers: TypeAlias = list[
    "capo_invoicing.types.procurement_portal_supplier.ProcurementPortalSupplier"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ProcurementPortalSuppliers:
    import capo_invoicing.types.procurement_portal_supplier

    out: ProcurementPortalSuppliers = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_invoicing.types.procurement_portal_supplier._deserialize_aws_json_1_0(
                item
            )
        )
    return out
