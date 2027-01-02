"""Generated from Smithy shape ``com.amazonaws.gamelift#DeleteContainerGroupDefinitionOutput``."""

from typing_extensions import TypedDict


class DeleteContainerGroupDefinitionOutput(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteContainerGroupDefinitionOutput:
    out: DeleteContainerGroupDefinitionOutput = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DeleteContainerGroupDefinitionOutput:
    out: DeleteContainerGroupDefinitionOutput = {}  # type: ignore[typeddict-item]
    return out
