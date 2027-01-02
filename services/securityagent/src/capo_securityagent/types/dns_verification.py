"""Generated from Smithy shape ``com.amazonaws.securityagent#DnsVerification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.dns_record_type


class DnsVerification(TypedDict, closed=True):
    token: NotRequired["str"]
    """<p>The verification token to include in the DNS record value.</p>"""
    dns_record_name: NotRequired["str"]
    """<p>The name of the DNS record to create for verification.</p>"""
    dns_record_type: NotRequired[
        "capo_securityagent.types.dns_record_type.DNSRecordType"
    ]
    """<p>The type of DNS record to create. Currently, only TXT is supported.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DnsVerification:
    out: DnsVerification = {}  # type: ignore[typeddict-item]
    if data.get("token") is not None:
        out["token"] = data["token"]
    if data.get("dnsRecordName") is not None:
        out["dns_record_name"] = data["dnsRecordName"]
    if data.get("dnsRecordType") is not None:
        import capo_securityagent.types.dns_record_type

        out["dns_record_type"] = (
            capo_securityagent.types.dns_record_type._deserialize_json(
                data["dnsRecordType"]
            )
        )
    return out
