"""Generated from Smithy shape ``com.amazonaws.appstream#LatestAppstreamAgentVersion``."""

from typing import Literal, TypeAlias, cast

LatestAppstreamAgentVersion: TypeAlias = Literal[
    "TRUE",
    "FALSE",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> LatestAppstreamAgentVersion:
    return cast(LatestAppstreamAgentVersion, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> LatestAppstreamAgentVersion:
    return cast(LatestAppstreamAgentVersion, data)
