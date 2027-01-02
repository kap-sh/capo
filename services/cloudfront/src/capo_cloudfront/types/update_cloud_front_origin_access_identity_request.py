"""Generated from Smithy shape ``com.amazonaws.cloudfront#UpdateCloudFrontOriginAccessIdentityRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.cloud_front_origin_access_identity_config
    import capo_cloudfront.types.string


class UpdateCloudFrontOriginAccessIdentityRequest(TypedDict, closed=True):
    cloud_front_origin_access_identity_config: "capo_cloudfront.types.cloud_front_origin_access_identity_config.CloudFrontOriginAccessIdentityConfig"
    """<p>The identity's configuration information.</p>"""
    id: "capo_cloudfront.types.string.string"
    """<p>The identity's id.</p>"""
    if_match: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The value of the <code>ETag</code> header that you received when retrieving the identity's configuration. For example: <code>E2QWRUHAPOMQZL</code>.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: UpdateCloudFrontOriginAccessIdentityRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_cloudfront.types.cloud_front_origin_access_identity_config

    capo_cloudfront.types.cloud_front_origin_access_identity_config._serialize_xml(
        value["cloud_front_origin_access_identity_config"],
        el,
        "CloudFrontOriginAccessIdentityConfig",
    )
