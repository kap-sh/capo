"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DnsRecordList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.dns_record

DnsRecordList: TypeAlias = list["capo_amplifygen3.types.dns_record.DnsRecord"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DnsRecordList:
    import capo_amplifygen3.types.dns_record

    out: DnsRecordList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.dns_record._deserialize_json(item))
    return out
