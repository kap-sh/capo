"""Generated from Smithy shape ``com.amazonaws.backupgateway#Tags``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup_gateway.types.tag

Tags: TypeAlias = list["capo_backup_gateway.types.tag.Tag"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Tags) -> list:
    import capo_backup_gateway.types.tag

    out: list = []
    for item in value:
        out.append(capo_backup_gateway.types.tag._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> Tags:
    import capo_backup_gateway.types.tag

    out: Tags = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backup_gateway.types.tag._deserialize_aws_json_1_0(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Tags) -> list:
    import capo_backup_gateway.types.tag

    out: list = []
    for item in value:
        out.append(capo_backup_gateway.types.tag._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> Tags:
    import capo_backup_gateway.types.tag

    out: Tags = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backup_gateway.types.tag._deserialize_cbor(item))
    return out
