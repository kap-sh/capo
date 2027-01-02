"""Generated from Smithy shape ``com.amazonaws.gamelift#DeleteGameSessionQueueOutput``."""

from typing_extensions import TypedDict


class DeleteGameSessionQueueOutput(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteGameSessionQueueOutput:
    out: DeleteGameSessionQueueOutput = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DeleteGameSessionQueueOutput:
    out: DeleteGameSessionQueueOutput = {}  # type: ignore[typeddict-item]
    return out
