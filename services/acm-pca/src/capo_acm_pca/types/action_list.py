"""Generated from Smithy shape ``com.amazonaws.acmpca#ActionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm_pca.types.action_type

ActionList: TypeAlias = list["capo_acm_pca.types.action_type.ActionType"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ActionList) -> list:
    import capo_acm_pca.types.action_type

    out: list = []
    for item in value:
        out.append(capo_acm_pca.types.action_type._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> ActionList:
    import capo_acm_pca.types.action_type

    out: ActionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_acm_pca.types.action_type._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ActionList) -> list:
    import capo_acm_pca.types.action_type

    out: list = []
    for item in value:
        out.append(capo_acm_pca.types.action_type._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> ActionList:
    import capo_acm_pca.types.action_type

    out: ActionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_acm_pca.types.action_type._deserialize_cbor(item))
    return out
