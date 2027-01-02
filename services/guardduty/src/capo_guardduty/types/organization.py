"""Generated from Smithy shape ``com.amazonaws.guardduty#Organization``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string


class Organization(TypedDict, closed=True):
    asn: NotRequired["capo_guardduty.types.string.String"]
    """<p>The Autonomous System Number (ASN) of the internet provider of the remote IP address.</p>"""
    asn_org: NotRequired["capo_guardduty.types.string.String"]
    """<p>The organization that registered this ASN.</p>"""
    isp: NotRequired["capo_guardduty.types.string.String"]
    """<p>The ISP information for the internet provider.</p>"""
    org: NotRequired["capo_guardduty.types.string.String"]
    """<p>The name of the internet provider.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Organization:
    out: Organization = {}  # type: ignore[typeddict-item]
    if data.get("asn") is not None:
        out["asn"] = data["asn"]
    if data.get("asnOrg") is not None:
        out["asn_org"] = data["asnOrg"]
    if data.get("isp") is not None:
        out["isp"] = data["isp"]
    if data.get("org") is not None:
        out["org"] = data["org"]
    return out
