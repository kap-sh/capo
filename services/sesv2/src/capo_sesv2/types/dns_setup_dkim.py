"""Generated from Smithy shape ``com.amazonaws.sesv2#DnsSetupDkim``."""

from typing_extensions import TypedDict


class DnsSetupDkim(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def serialize_json(value: DnsSetupDkim) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DnsSetupDkim:
    out: DnsSetupDkim = {}  # type: ignore[typeddict-item]
    return out
