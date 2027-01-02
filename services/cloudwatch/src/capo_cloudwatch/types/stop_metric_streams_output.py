"""Generated from Smithy shape ``com.amazonaws.cloudwatch#StopMetricStreamsOutput``."""

from typing_extensions import TypedDict

from capo_cloudwatch._protocol.xml import Element


class StopMetricStreamsOutput(TypedDict, closed=True):
    pass


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> StopMetricStreamsOutput:
    out: StopMetricStreamsOutput = {}  # type: ignore[typeddict-item]
    return out


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> StopMetricStreamsOutput:
    out: StopMetricStreamsOutput = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> StopMetricStreamsOutput:
    out: StopMetricStreamsOutput = {}  # type: ignore[typeddict-item]
    return out
