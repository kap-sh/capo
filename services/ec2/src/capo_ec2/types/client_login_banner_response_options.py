"""Generated from Smithy shape ``com.amazonaws.ec2#ClientLoginBannerResponseOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.string


class ClientLoginBannerResponseOptions(TypedDict, closed=True):
    enabled: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Current state of text banner feature.</p> <p>Valid values: <code>true | false</code> </p>"""
    banner_text: NotRequired["capo_ec2.types.string.String"]
    """<p>Customizable text that will be displayed in a banner on Amazon Web Services provided clients when a VPN session is established. UTF-8 encoded characters only. Maximum of 1400 characters.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ClientLoginBannerResponseOptions:
    out: ClientLoginBannerResponseOptions = {}  # type: ignore[typeddict-item]
    child_enabled = el.find("enabled")
    if child_enabled is not None:
        out["enabled"] = (child_enabled.text or "").lower() == "true"
    child_banner_text = el.find("bannerText")
    if child_banner_text is not None:
        out["banner_text"] = str(child_banner_text.text or "")
    return out
