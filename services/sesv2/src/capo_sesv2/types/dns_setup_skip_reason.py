"""Generated from Smithy shape ``com.amazonaws.sesv2#DnsSetupSkipReason``."""

from typing import Literal, TypeAlias, cast

"""<p>The reason a requested record set was skipped. The value can be one of the following:</p> <ul> <li> <p> <code>EXISTING_RECORD</code> – The name already holds a record, which Amazon SES keeps.</p> </li> <li> <p> <code>CONFLICT</code> – Amazon SES can't include this record set. Check the conditions documented for the requested record set. Correct the conflicting configuration or resolve the DNS lookup problem, then try again.</p> </li> <li> <p> <code>NOT_CONFIGURED</code> – The identity has nothing to publish for this set, for example when it has no custom MAIL FROM domain.</p> </li> <li> <p> <code>EXTERNAL_KEY</code> – The identity doesn't use Easy DKIM for signing, and you manage its DKIM records yourself.</p> </li> </ul>"""
DnsSetupSkipReason: TypeAlias = Literal[
    "EXISTING_RECORD",
    "CONFLICT",
    "NOT_CONFIGURED",
    "EXTERNAL_KEY",
]


# --- restJson1 ser/de ---
def serialize_json(value: DnsSetupSkipReason) -> str:
    return value


def deserialize_json(data: str) -> DnsSetupSkipReason:
    return cast(DnsSetupSkipReason, data)
