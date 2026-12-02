"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SubmitFeedbackOutput``."""

from typing_extensions import TypedDict


class SubmitFeedbackOutput(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SubmitFeedbackOutput) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> SubmitFeedbackOutput:
    out: SubmitFeedbackOutput = {}  # type: ignore[typeddict-item]
    return out
