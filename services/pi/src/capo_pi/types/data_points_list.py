"""Generated from Smithy shape ``com.amazonaws.pi#DataPointsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pi.types.data_point

DataPointsList: TypeAlias = list["capo_pi.types.data_point.DataPoint"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DataPointsList:
    import capo_pi.types.data_point

    out: DataPointsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pi.types.data_point._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> DataPointsList:
    import capo_pi.types.data_point

    out: DataPointsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pi.types.data_point._deserialize_cbor(item))
    return out
