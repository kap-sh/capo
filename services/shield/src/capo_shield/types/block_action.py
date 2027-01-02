"""Generated from Smithy shape ``com.amazonaws.shield#BlockAction``."""

from typing_extensions import TypedDict


class BlockAction(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BlockAction) -> dict:
    out: dict = {}
    return out


def _deserialize_aws_json_1_1(data: dict) -> BlockAction:
    out: BlockAction = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BlockAction) -> dict:
    out: dict = {}
    return out


def _deserialize_cbor(data: dict) -> BlockAction:
    out: BlockAction = {}  # type: ignore[typeddict-item]
    return out
