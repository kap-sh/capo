"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DnsRecordPurpose``."""

from typing import Literal, TypeAlias, cast

DnsRecordPurpose: TypeAlias = Literal[
    "CERTIFICATE_VALIDATION",
    "OWNERSHIP_VERIFICATION",
    "NAMESERVER_DELEGATION",
    "DNS_VALIDATION",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> DnsRecordPurpose:
    return cast(DnsRecordPurpose, data)
