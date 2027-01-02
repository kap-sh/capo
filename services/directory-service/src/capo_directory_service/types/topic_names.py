"""Generated from Smithy shape ``com.amazonaws.directoryservice#TopicNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service.types.topic_name

TopicNames: TypeAlias = list["capo_directory_service.types.topic_name.TopicName"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TopicNames) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TopicNames) -> list:
    return list(value)
