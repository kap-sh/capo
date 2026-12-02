"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DnsRecordType``."""

from typing import Literal, TypeAlias, cast

DnsRecordType: TypeAlias = Literal[
    "CNAME",
    "TXT",
    "A",
    "AAAA",
    "NS",
]


# --- restJson1 ser/de ---
def serialize_json(value: DnsRecordType) -> str:
    return value


def deserialize_json(data: str) -> DnsRecordType:
    return cast(DnsRecordType, data)
