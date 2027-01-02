"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#InstanceMetadataTagsEnum``."""

from typing import Literal, TypeAlias

InstanceMetadataTagsEnum: TypeAlias = Literal[
    "enabled",
    "disabled",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: InstanceMetadataTagsEnum) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: InstanceMetadataTagsEnum) -> str:
    return value
