"""Generated from Smithy shape ``com.amazonaws.directoryservice#RegisterEventTopicResult``."""

from typing_extensions import TypedDict


class RegisterEventTopicResult(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RegisterEventTopicResult:
    out: RegisterEventTopicResult = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> RegisterEventTopicResult:
    out: RegisterEventTopicResult = {}  # type: ignore[typeddict-item]
    return out
