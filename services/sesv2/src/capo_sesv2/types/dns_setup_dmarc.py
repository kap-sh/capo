"""Generated from Smithy shape ``com.amazonaws.sesv2#DnsSetupDmarc``."""

from typing_extensions import TypedDict


class DnsSetupDmarc(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def serialize_json(value: DnsSetupDmarc) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DnsSetupDmarc:
    out: DnsSetupDmarc = {}  # type: ignore[typeddict-item]
    return out
