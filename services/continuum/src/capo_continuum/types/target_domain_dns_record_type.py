"""Generated from Smithy shape ``com.amazonaws.continuum#TargetDomainDnsRecordType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of DNS record used to verify ownership of a target domain.</p>"""
TargetDomainDnsRecordType: TypeAlias = Literal["TXT",]


# --- restJson1 ser/de ---
def serialize_json(value: TargetDomainDnsRecordType) -> str:
    return value


def deserialize_json(data: str) -> TargetDomainDnsRecordType:
    return cast(TargetDomainDnsRecordType, data)
