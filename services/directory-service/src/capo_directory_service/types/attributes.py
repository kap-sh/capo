"""Generated from Smithy shape ``com.amazonaws.directoryservice#Attributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service.types.attribute

Attributes: TypeAlias = list["capo_directory_service.types.attribute.Attribute"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Attributes) -> list:
    import capo_directory_service.types.attribute

    out: list = []
    for item in value:
        out.append(capo_directory_service.types.attribute._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> Attributes:
    import capo_directory_service.types.attribute

    out: Attributes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_directory_service.types.attribute._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Attributes) -> list:
    import capo_directory_service.types.attribute

    out: list = []
    for item in value:
        out.append(capo_directory_service.types.attribute._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> Attributes:
    import capo_directory_service.types.attribute

    out: Attributes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_directory_service.types.attribute._deserialize_cbor(item))
    return out
