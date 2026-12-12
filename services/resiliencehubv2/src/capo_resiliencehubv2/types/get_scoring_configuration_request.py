"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#GetScoringConfigurationRequest``."""

from typing_extensions import TypedDict


class GetScoringConfigurationRequest(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def serialize_json(value: GetScoringConfigurationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetScoringConfigurationRequest:
    out: GetScoringConfigurationRequest = {}  # type: ignore[typeddict-item]
    return out
