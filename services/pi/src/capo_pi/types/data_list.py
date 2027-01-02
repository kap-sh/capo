"""Generated from Smithy shape ``com.amazonaws.pi#DataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pi.types.data

DataList: TypeAlias = list["capo_pi.types.data.Data"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DataList:
    import capo_pi.types.data

    out: DataList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pi.types.data._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> DataList:
    import capo_pi.types.data

    out: DataList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pi.types.data._deserialize_cbor(item))
    return out
