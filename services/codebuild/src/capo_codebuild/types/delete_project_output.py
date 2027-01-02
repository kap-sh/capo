"""Generated from Smithy shape ``com.amazonaws.codebuild#DeleteProjectOutput``."""

from typing_extensions import TypedDict


class DeleteProjectOutput(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteProjectOutput:
    out: DeleteProjectOutput = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DeleteProjectOutput:
    out: DeleteProjectOutput = {}  # type: ignore[typeddict-item]
    return out
