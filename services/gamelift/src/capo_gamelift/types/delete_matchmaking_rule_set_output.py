"""Generated from Smithy shape ``com.amazonaws.gamelift#DeleteMatchmakingRuleSetOutput``."""

from typing_extensions import TypedDict


class DeleteMatchmakingRuleSetOutput(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteMatchmakingRuleSetOutput:
    out: DeleteMatchmakingRuleSetOutput = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DeleteMatchmakingRuleSetOutput:
    out: DeleteMatchmakingRuleSetOutput = {}  # type: ignore[typeddict-item]
    return out
