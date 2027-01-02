"""Generated from Smithy shape ``com.amazonaws.appstream#NetworkOptimizerStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of network optimization for a stack. Valid values are ENABLED (Always on in the console) and DISABLED (Always off in the console). To use the AWS default, don't specify a network optimization configuration.</p>"""
NetworkOptimizerStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NetworkOptimizerStatus) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> NetworkOptimizerStatus:
    return cast(NetworkOptimizerStatus, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: NetworkOptimizerStatus) -> str:
    return value


def _deserialize_cbor(data: str) -> NetworkOptimizerStatus:
    return cast(NetworkOptimizerStatus, data)
