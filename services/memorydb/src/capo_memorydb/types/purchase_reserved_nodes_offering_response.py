"""Generated from Smithy shape ``com.amazonaws.memorydb#PurchaseReservedNodesOfferingResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.reserved_node


class PurchaseReservedNodesOfferingResponse(TypedDict, closed=True):
    reserved_node: NotRequired["capo_memorydb.types.reserved_node.ReservedNode"]
    """<p>Represents the output of a <code>PurchaseReservedNodesOffering</code> operation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PurchaseReservedNodesOfferingResponse:
    out: PurchaseReservedNodesOfferingResponse = {}  # type: ignore[typeddict-item]
    if data.get("ReservedNode") is not None:
        import capo_memorydb.types.reserved_node

        out["reserved_node"] = (
            capo_memorydb.types.reserved_node._deserialize_aws_json_1_1(
                data["ReservedNode"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> PurchaseReservedNodesOfferingResponse:
    out: PurchaseReservedNodesOfferingResponse = {}  # type: ignore[typeddict-item]
    if data.get("ReservedNode") is not None:
        import capo_memorydb.types.reserved_node

        out["reserved_node"] = capo_memorydb.types.reserved_node._deserialize_cbor(
            data["ReservedNode"]
        )
    return out
