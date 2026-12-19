"""Generated from Smithy shape ``com.amazonaws.sesv2#CreateDnsSetupUrlResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_sesv2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_sesv2.types.dns_setup_provider
    import capo_sesv2.types.dns_setup_records
    import capo_sesv2.types.dns_setup_url


class CreateDnsSetupUrlResponse(TypedDict, closed=True):
    setup_url: NotRequired["capo_sesv2.types.dns_setup_url.DnsSetupUrl"]
    """<p>The setup URL to open at the DNS provider to approve the record updates. This field is present only when at least one requested record set is <code>INCLUDED</code>.</p>"""
    setup_records: "capo_sesv2.types.dns_setup_records.DnsSetupRecords"
    """<p>The outcome for each requested record set. There is one entry for each block that you supplied in the request.</p>"""
    dns_provider: NotRequired["capo_sesv2.types.dns_setup_provider.DnsSetupProvider"]
    """<p>This field contains the name of the DNS provider that Amazon SES identified for the domain.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateDnsSetupUrlResponse) -> dict:
    out: dict = {}
    if "setup_url" in value:
        out["SetupUrl"] = value["setup_url"]
    import capo_sesv2.types.dns_setup_records

    out["SetupRecords"] = capo_sesv2.types.dns_setup_records.serialize_json(
        value["setup_records"]
    )
    if "dns_provider" in value:
        out["DnsProvider"] = value["dns_provider"]
    return out


def deserialize_json(data: dict) -> CreateDnsSetupUrlResponse:
    out: CreateDnsSetupUrlResponse = {}  # type: ignore[typeddict-item]
    if data.get("SetupUrl") is not None:
        out["setup_url"] = data["SetupUrl"]
    if data.get("SetupRecords") is not None:
        import capo_sesv2.types.dns_setup_records

        out["setup_records"] = capo_sesv2.types.dns_setup_records.deserialize_json(
            data["SetupRecords"]
        )
    else:
        raise DeserializationError("CreateDnsSetupUrlResponse.setup_records required")
    if data.get("DnsProvider") is not None:
        out["dns_provider"] = data["DnsProvider"]
    return out


def redact_sensitive(value: CreateDnsSetupUrlResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "setup_url" in value:
        out["setup_url"] = "*** Sensitive Data Redacted ***"
    return out
