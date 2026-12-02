"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#TrustCenterCertificationAttribute``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.non_empty_string
    import capo_marketplace_discovery.types.url


class TrustCenterCertificationAttribute(TypedDict, closed=True):
    certification_type: (
        "capo_marketplace_discovery.types.non_empty_string.NonEmptyString"
    )
    """<p>The certification type. The set of values is open and can include provider-defined certifications.</p>"""
    display_name: "capo_marketplace_discovery.types.non_empty_string.NonEmptyString"
    """<p>The authoritative certification name displayed to you.</p>"""
    logo_url: "capo_marketplace_discovery.types.url.URL"
    """<p>The URL of the certification logo.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: TrustCenterCertificationAttribute) -> dict:
    out: dict = {}
    out["certificationType"] = value["certification_type"]
    out["displayName"] = value["display_name"]
    out["logoUrl"] = value["logo_url"]
    return out


def deserialize_json(data: dict) -> TrustCenterCertificationAttribute:
    out: TrustCenterCertificationAttribute = {}  # type: ignore[typeddict-item]
    if data.get("certificationType") is not None:
        out["certification_type"] = data["certificationType"]
    else:
        out["certification_type"] = ""
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    else:
        out["display_name"] = ""
    if data.get("logoUrl") is not None:
        out["logo_url"] = data["logoUrl"]
    else:
        out["logo_url"] = ""
    return out
