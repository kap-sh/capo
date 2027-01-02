"""Generated from Smithy shape ``com.amazonaws.workspaces#StreamingExperiencePreferredProtocolEnum``."""

from typing import Literal, TypeAlias, cast

StreamingExperiencePreferredProtocolEnum: TypeAlias = Literal[
    "TCP",
    "UDP",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StreamingExperiencePreferredProtocolEnum) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> StreamingExperiencePreferredProtocolEnum:
    return cast(StreamingExperiencePreferredProtocolEnum, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StreamingExperiencePreferredProtocolEnum) -> str:
    return value


def _deserialize_cbor(data: str) -> StreamingExperiencePreferredProtocolEnum:
    return cast(StreamingExperiencePreferredProtocolEnum, data)
