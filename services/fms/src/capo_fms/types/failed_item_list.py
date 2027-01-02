"""Generated from Smithy shape ``com.amazonaws.fms#FailedItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fms.types.failed_item

FailedItemList: TypeAlias = list["capo_fms.types.failed_item.FailedItem"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FailedItemList:
    import capo_fms.types.failed_item

    out: FailedItemList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fms.types.failed_item._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> FailedItemList:
    import capo_fms.types.failed_item

    out: FailedItemList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fms.types.failed_item._deserialize_cbor(item))
    return out
