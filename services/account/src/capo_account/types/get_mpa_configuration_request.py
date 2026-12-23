"""Generated from Smithy shape ``com.amazonaws.account#GetMpaConfigurationRequest``."""

from typing_extensions import TypedDict


class GetMpaConfigurationRequest(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def serialize_json(value: GetMpaConfigurationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetMpaConfigurationRequest:
    out: GetMpaConfigurationRequest = {}  # type: ignore[typeddict-item]
    return out
