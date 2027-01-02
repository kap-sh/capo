"""Generated from Smithy shape ``com.amazonaws.kiroadmin#Groups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kiro_admin.types.group

Groups: TypeAlias = list["capo_kiro_admin.types.group.Group"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> Groups:
    import capo_kiro_admin.types.group

    out: Groups = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kiro_admin.types.group._deserialize_aws_json_1_0(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> Groups:
    import capo_kiro_admin.types.group

    out: Groups = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kiro_admin.types.group._deserialize_cbor(item))
    return out
