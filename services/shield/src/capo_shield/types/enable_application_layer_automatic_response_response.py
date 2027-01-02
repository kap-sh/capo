"""Generated from Smithy shape ``com.amazonaws.shield#EnableApplicationLayerAutomaticResponseResponse``."""

from typing_extensions import TypedDict


class EnableApplicationLayerAutomaticResponseResponse(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> EnableApplicationLayerAutomaticResponseResponse:
    out: EnableApplicationLayerAutomaticResponseResponse = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> EnableApplicationLayerAutomaticResponseResponse:
    out: EnableApplicationLayerAutomaticResponseResponse = {}  # type: ignore[typeddict-item]
    return out
