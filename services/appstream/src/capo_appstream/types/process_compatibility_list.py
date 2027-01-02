"""Generated from Smithy shape ``com.amazonaws.appstream#ProcessCompatibilityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appstream.types.process_image_name

ProcessCompatibilityList: TypeAlias = list[
    "capo_appstream.types.process_image_name.ProcessImageName"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProcessCompatibilityList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ProcessCompatibilityList:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ProcessCompatibilityList) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> ProcessCompatibilityList:
    return [item for item in data if item is not None]
