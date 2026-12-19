"""Generated from Smithy shape ``com.amazonaws.coda#PutAccessGroupPolicyOutput``."""

from typing_extensions import TypedDict


class PutAccessGroupPolicyOutput(TypedDict, closed=True):
    pass


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: PutAccessGroupPolicyOutput) -> dict:
    out: dict = {}
    return out


def deserialize_aws_json_1_0(data: dict) -> PutAccessGroupPolicyOutput:
    out: PutAccessGroupPolicyOutput = {}  # type: ignore[typeddict-item]
    return out
