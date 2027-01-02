"""Generated from Smithy shape ``com.amazonaws.cloudwatch#SlidingWindow``."""

from typing_extensions import TypedDict

from capo_cloudwatch._protocol.xml import Element


class SlidingWindow(TypedDict, closed=True):
    pass


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SlidingWindow) -> dict:
    out: dict = {}
    return out


def _deserialize_aws_json_1_0(data: dict) -> SlidingWindow:
    out: SlidingWindow = {}  # type: ignore[typeddict-item]
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    value: SlidingWindow, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pass


def _deserialize_query(el: Element) -> SlidingWindow:
    out: SlidingWindow = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SlidingWindow) -> dict:
    out: dict = {}
    return out


def _deserialize_cbor(data: dict) -> SlidingWindow:
    out: SlidingWindow = {}  # type: ignore[typeddict-item]
    return out
