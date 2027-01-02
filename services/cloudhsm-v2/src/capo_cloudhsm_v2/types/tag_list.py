"""Generated from Smithy shape ``com.amazonaws.cloudhsmv2#TagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudhsm_v2.types.tag

TagList: TypeAlias = list["capo_cloudhsm_v2.types.tag.Tag"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagList) -> list:
    import capo_cloudhsm_v2.types.tag

    out: list = []
    for item in value:
        out.append(capo_cloudhsm_v2.types.tag._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> TagList:
    import capo_cloudhsm_v2.types.tag

    out: TagList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudhsm_v2.types.tag._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagList) -> list:
    import capo_cloudhsm_v2.types.tag

    out: list = []
    for item in value:
        out.append(capo_cloudhsm_v2.types.tag._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> TagList:
    import capo_cloudhsm_v2.types.tag

    out: TagList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudhsm_v2.types.tag._deserialize_cbor(item))
    return out
