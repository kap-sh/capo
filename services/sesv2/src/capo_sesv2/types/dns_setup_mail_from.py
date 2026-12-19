"""Generated from Smithy shape ``com.amazonaws.sesv2#DnsSetupMailFrom``."""

from typing_extensions import TypedDict


class DnsSetupMailFrom(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def serialize_json(value: DnsSetupMailFrom) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DnsSetupMailFrom:
    out: DnsSetupMailFrom = {}  # type: ignore[typeddict-item]
    return out
