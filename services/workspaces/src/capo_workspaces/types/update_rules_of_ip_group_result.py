"""Generated from Smithy shape ``com.amazonaws.workspaces#UpdateRulesOfIpGroupResult``."""

from typing_extensions import TypedDict


class UpdateRulesOfIpGroupResult(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateRulesOfIpGroupResult:
    out: UpdateRulesOfIpGroupResult = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> UpdateRulesOfIpGroupResult:
    out: UpdateRulesOfIpGroupResult = {}  # type: ignore[typeddict-item]
    return out
