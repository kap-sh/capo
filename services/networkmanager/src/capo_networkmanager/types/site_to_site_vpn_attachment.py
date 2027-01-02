"""Generated from Smithy shape ``com.amazonaws.networkmanager#SiteToSiteVpnAttachment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.attachment
    import capo_networkmanager.types.vpn_connection_arn


class SiteToSiteVpnAttachment(TypedDict, closed=True):
    attachment: NotRequired["capo_networkmanager.types.attachment.Attachment"]
    """<p>Provides details about a site-to-site VPN attachment.</p>"""
    vpn_connection_arn: NotRequired[
        "capo_networkmanager.types.vpn_connection_arn.VpnConnectionArn"
    ]
    """<p>The ARN of the site-to-site VPN attachment. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SiteToSiteVpnAttachment:
    out: SiteToSiteVpnAttachment = {}  # type: ignore[typeddict-item]
    if data.get("Attachment") is not None:
        import capo_networkmanager.types.attachment

        out["attachment"] = capo_networkmanager.types.attachment._deserialize_json(
            data["Attachment"]
        )
    if data.get("VpnConnectionArn") is not None:
        out["vpn_connection_arn"] = data["VpnConnectionArn"]
    return out
