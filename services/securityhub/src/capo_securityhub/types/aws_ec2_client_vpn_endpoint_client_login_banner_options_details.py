"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEc2ClientVpnEndpointClientLoginBannerOptionsDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.boolean
    import capo_securityhub.types.non_empty_string


class AwsEc2ClientVpnEndpointClientLoginBannerOptionsDetails(TypedDict, closed=True):
    enabled: NotRequired["capo_securityhub.types.boolean.Boolean"]
    """<p> Current state of text banner feature. </p>"""
    banner_text: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> Customizable text that will be displayed in a banner on Amazon Web Services provided clients when a VPN session is established. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsEc2ClientVpnEndpointClientLoginBannerOptionsDetails,
) -> dict:
    out: dict = {}
    if "enabled" in value:
        out["Enabled"] = value["enabled"]
    if "banner_text" in value:
        out["BannerText"] = value["banner_text"]
    return out


def _deserialize_json(
    data: dict,
) -> AwsEc2ClientVpnEndpointClientLoginBannerOptionsDetails:
    out: AwsEc2ClientVpnEndpointClientLoginBannerOptionsDetails = {}  # type: ignore[typeddict-item]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    if data.get("BannerText") is not None:
        out["banner_text"] = data["BannerText"]
    return out
