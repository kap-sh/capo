"""Generated from Smithy shape ``com.amazonaws.codepipeline#FailureType``."""

from typing import Literal, TypeAlias

FailureType: TypeAlias = Literal[
    "JobFailed",
    "ConfigurationError",
    "PermissionError",
    "RevisionOutOfSync",
    "RevisionUnavailable",
    "SystemUnavailable",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FailureType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FailureType) -> str:
    return value
