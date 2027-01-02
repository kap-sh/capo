"""Generated from Smithy shape ``com.amazonaws.directoryservice#EnableCAEnrollmentPolicyResult``."""

from typing_extensions import TypedDict


class EnableCAEnrollmentPolicyResult(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EnableCAEnrollmentPolicyResult:
    out: EnableCAEnrollmentPolicyResult = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> EnableCAEnrollmentPolicyResult:
    out: EnableCAEnrollmentPolicyResult = {}  # type: ignore[typeddict-item]
    return out
