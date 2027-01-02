"""Generated from Smithy shape ``com.amazonaws.ec2#PurchaseRequestSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.purchase_request

PurchaseRequestSet: TypeAlias = list["capo_ec2.types.purchase_request.PurchaseRequest"]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: PurchaseRequestSet, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.purchase_request

        capo_ec2.types.purchase_request._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
