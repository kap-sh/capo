"""Generated from Smithy shape ``com.amazonaws.cloudfront#GetCloudFrontOriginAccessIdentityResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.cloud_front_origin_access_identity
    import capo_cloudfront.types.string


class GetCloudFrontOriginAccessIdentityResult(TypedDict, closed=True):
    cloud_front_origin_access_identity: NotRequired[
        "capo_cloudfront.types.cloud_front_origin_access_identity.CloudFrontOriginAccessIdentity"
    ]
    """<p>The origin access identity's information.</p>"""
    e_tag: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The current version of the origin access identity's information. For example: <code>E2QWRUHAPOMQZL</code>.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetCloudFrontOriginAccessIdentityResult:
    out: GetCloudFrontOriginAccessIdentityResult = {}  # type: ignore[typeddict-item]
    child_cloud_front_origin_access_identity = el.find("CloudFrontOriginAccessIdentity")
    if child_cloud_front_origin_access_identity is not None:
        import capo_cloudfront.types.cloud_front_origin_access_identity

        out["cloud_front_origin_access_identity"] = (
            capo_cloudfront.types.cloud_front_origin_access_identity._deserialize_xml(
                child_cloud_front_origin_access_identity
            )
        )
    return out
