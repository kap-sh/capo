"""Generated from Smithy shape ``com.amazonaws.continuum#TargetDomainDnsVerification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.target_domain_dns_record_type


class TargetDomainDnsVerification(TypedDict, closed=True):
    token: NotRequired["str"]
    """<p>Token used to verify domain ownership.</p>"""
    dns_record_name: NotRequired["str"]
    """<p>Record name to be added in DNS for target domain.</p>"""
    dns_record_type: NotRequired[
        "capo_continuum.types.target_domain_dns_record_type.TargetDomainDnsRecordType"
    ]
    """<p>Type of record to be added in DNS for target domain.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: TargetDomainDnsVerification) -> dict:
    out: dict = {}
    if "token" in value:
        out["token"] = value["token"]
    if "dns_record_name" in value:
        out["dnsRecordName"] = value["dns_record_name"]
    if "dns_record_type" in value:
        import capo_continuum.types.target_domain_dns_record_type

        out["dnsRecordType"] = (
            capo_continuum.types.target_domain_dns_record_type.serialize_json(
                value["dns_record_type"]
            )
        )
    return out


def deserialize_json(data: dict) -> TargetDomainDnsVerification:
    out: TargetDomainDnsVerification = {}  # type: ignore[typeddict-item]
    if data.get("token") is not None:
        out["token"] = data["token"]
    if data.get("dnsRecordName") is not None:
        out["dns_record_name"] = data["dnsRecordName"]
    if data.get("dnsRecordType") is not None:
        import capo_continuum.types.target_domain_dns_record_type

        out["dns_record_type"] = (
            capo_continuum.types.target_domain_dns_record_type.deserialize_json(
                data["dnsRecordType"]
            )
        )
    return out
