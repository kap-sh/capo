"""Generated from Smithy shape ``com.amazonaws.sesv2#DnsSetupRecordsOutcome``."""

from typing import Literal, TypeAlias, cast

"""<p>Specifies whether the records for a requested set are included in the URL. The value can be one of the following:</p> <ul> <li> <p> <code>INCLUDED</code> – The records for this set are included in the URL.</p> </li> <li> <p> <code>SKIPPED</code> – The records for this set aren't included in the URL. The <code>Reason</code> field explains why.</p> </li> </ul>"""
DnsSetupRecordsOutcome: TypeAlias = Literal[
    "INCLUDED",
    "SKIPPED",
]


# --- restJson1 ser/de ---
def serialize_json(value: DnsSetupRecordsOutcome) -> str:
    return value


def deserialize_json(data: str) -> DnsSetupRecordsOutcome:
    return cast(DnsSetupRecordsOutcome, data)
