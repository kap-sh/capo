"""Generated from Smithy shape ``com.amazonaws.pinpoint#APNSVoipSandboxChannelRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__boolean
    import capo_pinpoint.types.__string


class APNSVoipSandboxChannelRequest(TypedDict, closed=True):
    bundle_id: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The bundle identifier that's assigned to your iOS app. This identifier is used for APNs tokens.</p>"""
    certificate: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The APNs client certificate that you received from Apple, if you want Amazon Pinpoint to communicate with the APNs sandbox environment by using an APNs certificate.</p>"""
    default_authentication_method: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The default authentication method that you want Amazon Pinpoint to use when authenticating with the APNs sandbox environment for this channel, key or certificate.</p>"""
    enabled: NotRequired["capo_pinpoint.types.__boolean.__boolean"]
    """<p>Specifies whether the APNs VoIP sandbox channel is enabled for the application.</p>"""
    private_key: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The private key for the APNs client certificate that you want Amazon Pinpoint to use to communicate with the APNs sandbox environment.</p>"""
    team_id: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The identifier that's assigned to your Apple developer account team. This identifier is used for APNs tokens.</p>"""
    token_key: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The authentication key to use for APNs tokens.</p>"""
    token_key_id: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The key identifier that's assigned to your APNs signing key, if you want Amazon Pinpoint to communicate with the APNs sandbox environment by using APNs tokens.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: APNSVoipSandboxChannelRequest) -> dict:
    out: dict = {}
    if "bundle_id" in value:
        out["BundleId"] = value["bundle_id"]
    if "certificate" in value:
        out["Certificate"] = value["certificate"]
    if "default_authentication_method" in value:
        out["DefaultAuthenticationMethod"] = value["default_authentication_method"]
    if "enabled" in value:
        out["Enabled"] = value["enabled"]
    if "private_key" in value:
        out["PrivateKey"] = value["private_key"]
    if "team_id" in value:
        out["TeamId"] = value["team_id"]
    if "token_key" in value:
        out["TokenKey"] = value["token_key"]
    if "token_key_id" in value:
        out["TokenKeyId"] = value["token_key_id"]
    return out
