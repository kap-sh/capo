"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#PutOriginEndpointPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackagev2.types.cdn_auth_configuration
    import capo_mediapackagev2.types.policy_text
    import capo_mediapackagev2.types.resource_name


class PutOriginEndpointPolicyRequest(TypedDict, closed=True):
    channel_group_name: "capo_mediapackagev2.types.resource_name.ResourceName"
    """<p>The name that describes the channel group. The name is the primary identifier for the channel group, and must be unique for your account in the AWS Region.</p>"""
    channel_name: "capo_mediapackagev2.types.resource_name.ResourceName"
    """<p>The name that describes the channel. The name is the primary identifier for the channel, and must be unique for your account in the AWS Region and channel group. </p>"""
    origin_endpoint_name: "capo_mediapackagev2.types.resource_name.ResourceName"
    """<p>The name that describes the origin endpoint. The name is the primary identifier for the origin endpoint, and and must be unique for your account in the AWS Region and channel. </p>"""
    policy: "capo_mediapackagev2.types.policy_text.PolicyText"
    """<p>The policy to attach to the specified origin endpoint.</p>"""
    cdn_auth_configuration: NotRequired[
        "capo_mediapackagev2.types.cdn_auth_configuration.CdnAuthConfiguration"
    ]
    """<p>The settings for using authorization headers between the MediaPackage endpoint and your CDN. </p> <p>For information about CDN authorization, see <a href="https://docs.aws.amazon.com/mediapackage/latest/userguide/cdn-auth.html">CDN authorization in Elemental MediaPackage</a> in the MediaPackage user guide. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutOriginEndpointPolicyRequest) -> dict:
    out: dict = {}
    out["Policy"] = value["policy"]
    if "cdn_auth_configuration" in value:
        import capo_mediapackagev2.types.cdn_auth_configuration

        out["CdnAuthConfiguration"] = (
            capo_mediapackagev2.types.cdn_auth_configuration._serialize_json(
                value["cdn_auth_configuration"]
            )
        )
    return out
