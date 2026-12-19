"""Generated from Smithy shape ``com.amazonaws.coda#GetSettingsInput``."""

from typing_extensions import TypedDict


class GetSettingsInput(TypedDict, closed=True):
    pass


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetSettingsInput) -> dict:
    out: dict = {}
    return out


def deserialize_aws_json_1_0(data: dict) -> GetSettingsInput:
    out: GetSettingsInput = {}  # type: ignore[typeddict-item]
    return out
