"""Generated from Smithy shape ``com.amazonaws.directoryservice#Tags``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service.types.tag

Tags: TypeAlias = list["capo_directory_service.types.tag.Tag"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Tags) -> list:
    import capo_directory_service.types.tag

    out: list = []
    for item in value:
        out.append(capo_directory_service.types.tag._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> Tags:
    import capo_directory_service.types.tag

    out: Tags = []
    for item in data:
        if item is None:
            continue
        out.append(capo_directory_service.types.tag._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Tags) -> list:
    import capo_directory_service.types.tag

    out: list = []
    for item in value:
        out.append(capo_directory_service.types.tag._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> Tags:
    import capo_directory_service.types.tag

    out: Tags = []
    for item in data:
        if item is None:
            continue
        out.append(capo_directory_service.types.tag._deserialize_cbor(item))
    return out
