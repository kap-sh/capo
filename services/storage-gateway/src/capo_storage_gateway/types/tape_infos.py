"""Generated from Smithy shape ``com.amazonaws.storagegateway#TapeInfos``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_storage_gateway.types.tape_info

TapeInfos: TypeAlias = list["capo_storage_gateway.types.tape_info.TapeInfo"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TapeInfos:
    import capo_storage_gateway.types.tape_info

    out: TapeInfos = []
    for item in data:
        if item is None:
            continue
        out.append(capo_storage_gateway.types.tape_info._deserialize_aws_json_1_1(item))
    return out
