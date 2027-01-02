"""Generated from Smithy shape ``com.amazonaws.fms#FailedItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fms.types.failed_item_reason
    import capo_fms.types.identifier


class FailedItem(TypedDict, closed=True):
    uri: NotRequired["capo_fms.types.identifier.Identifier"]
    """<p>The univeral resource indicator (URI) of the resource that failed.</p>"""
    reason: NotRequired["capo_fms.types.failed_item_reason.FailedItemReason"]
    """<p>The reason the resource's association could not be updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FailedItem:
    out: FailedItem = {}  # type: ignore[typeddict-item]
    if data.get("URI") is not None:
        out["uri"] = data["URI"]
    if data.get("Reason") is not None:
        import capo_fms.types.failed_item_reason

        out["reason"] = capo_fms.types.failed_item_reason._deserialize_aws_json_1_1(
            data["Reason"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> FailedItem:
    out: FailedItem = {}  # type: ignore[typeddict-item]
    if data.get("URI") is not None:
        out["uri"] = data["URI"]
    if data.get("Reason") is not None:
        import capo_fms.types.failed_item_reason

        out["reason"] = capo_fms.types.failed_item_reason._deserialize_cbor(
            data["Reason"]
        )
    return out
