"""Generated from Smithy shape ``com.amazonaws.sesv2#DnsSetupBimi``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.dns_setup_bimi_url


class DnsSetupBimi(TypedDict, closed=True):
    logo_url: "capo_sesv2.types.dns_setup_bimi_url.DnsSetupBimiUrl"
    """<p>The HTTPS URL of the brand logo to reference in the BIMI record. This value is required when you request a BIMI record.</p>"""
    certificate_url: NotRequired["capo_sesv2.types.dns_setup_bimi_url.DnsSetupBimiUrl"]
    """<p>The HTTPS URL of the Verified Mark Certificate (VMC) to reference in the BIMI record. This value is optional.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DnsSetupBimi) -> dict:
    out: dict = {}
    out["LogoUrl"] = value["logo_url"]
    if "certificate_url" in value:
        out["CertificateUrl"] = value["certificate_url"]
    return out


def deserialize_json(data: dict) -> DnsSetupBimi:
    out: DnsSetupBimi = {}  # type: ignore[typeddict-item]
    if data.get("LogoUrl") is not None:
        out["logo_url"] = data["LogoUrl"]
    else:
        out["logo_url"] = ""
    if data.get("CertificateUrl") is not None:
        out["certificate_url"] = data["CertificateUrl"]
    return out
