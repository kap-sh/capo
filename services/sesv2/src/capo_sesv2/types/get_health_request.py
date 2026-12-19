"""Generated from Smithy shape ``com.amazonaws.sesv2#GetHealthRequest``."""

from typing_extensions import TypedDict


class GetHealthRequest(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def serialize_json(value: GetHealthRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetHealthRequest:
    out: GetHealthRequest = {}  # type: ignore[typeddict-item]
    return out
