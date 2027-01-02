"""Generated from Smithy shape ``com.amazonaws.fms#BatchDisassociateResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_fms.types.failed_item_list
    import capo_fms.types.identifier


class BatchDisassociateResourceResponse(TypedDict, closed=True):
    resource_set_identifier: "capo_fms.types.identifier.Identifier"
    """<p>A unique identifier for the resource set, used in a request to refer to the resource set.</p>"""
    failed_items: "capo_fms.types.failed_item_list.FailedItemList"
    """<p>The resources that failed to disassociate from the resource set.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchDisassociateResourceResponse:
    out: BatchDisassociateResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceSetIdentifier") is not None:
        out["resource_set_identifier"] = data["ResourceSetIdentifier"]
    else:
        out["resource_set_identifier"] = ""
    if data.get("FailedItems") is not None:
        import capo_fms.types.failed_item_list

        out["failed_items"] = capo_fms.types.failed_item_list._deserialize_aws_json_1_1(
            data["FailedItems"]
        )
    else:
        out["failed_items"] = []
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> BatchDisassociateResourceResponse:
    out: BatchDisassociateResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceSetIdentifier") is not None:
        out["resource_set_identifier"] = data["ResourceSetIdentifier"]
    else:
        out["resource_set_identifier"] = ""
    if data.get("FailedItems") is not None:
        import capo_fms.types.failed_item_list

        out["failed_items"] = capo_fms.types.failed_item_list._deserialize_cbor(
            data["FailedItems"]
        )
    else:
        out["failed_items"] = []
    return out
