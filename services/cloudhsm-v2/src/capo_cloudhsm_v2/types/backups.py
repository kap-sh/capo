"""Generated from Smithy shape ``com.amazonaws.cloudhsmv2#Backups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudhsm_v2.types.backup

Backups: TypeAlias = list["capo_cloudhsm_v2.types.backup.Backup"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Backups:
    import capo_cloudhsm_v2.types.backup

    out: Backups = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudhsm_v2.types.backup._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> Backups:
    import capo_cloudhsm_v2.types.backup

    out: Backups = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudhsm_v2.types.backup._deserialize_cbor(item))
    return out
