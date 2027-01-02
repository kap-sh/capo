"""Generated from Smithy shape ``com.amazonaws.networkmanager#UpdateLinkRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.bandwidth
    import capo_networkmanager.types.constrained_string
    import capo_networkmanager.types.global_network_id
    import capo_networkmanager.types.link_id


class UpdateLinkRequest(TypedDict, closed=True):
    global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId"
    """<p>The ID of the global network.</p>"""
    link_id: "capo_networkmanager.types.link_id.LinkId"
    """<p>The ID of the link.</p>"""
    description: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>A description of the link.</p> <p>Constraints: Maximum length of 256 characters.</p>"""
    type: NotRequired["capo_networkmanager.types.constrained_string.ConstrainedString"]
    """<p>The type of the link.</p> <p>Constraints: Maximum length of 128 characters.</p>"""
    bandwidth: NotRequired["capo_networkmanager.types.bandwidth.Bandwidth"]
    """<p>The upload and download speed in Mbps. </p>"""
    provider: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The provider of the link.</p> <p>Constraints: Maximum length of 128 characters.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateLinkRequest) -> dict:
    out: dict = {}
    if "description" in value:
        out["Description"] = value["description"]
    if "type" in value:
        out["Type"] = value["type"]
    if "bandwidth" in value:
        import capo_networkmanager.types.bandwidth

        out["Bandwidth"] = capo_networkmanager.types.bandwidth._serialize_json(
            value["bandwidth"]
        )
    if "provider" in value:
        out["Provider"] = value["provider"]
    return out
