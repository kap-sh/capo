"""Generated from Smithy shape ``com.amazonaws.cloudfront#ListCloudFrontOriginAccessIdentitiesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.cloud_front_origin_access_identity_list


class ListCloudFrontOriginAccessIdentitiesResult(TypedDict, closed=True):
    cloud_front_origin_access_identity_list: NotRequired[
        "capo_cloudfront.types.cloud_front_origin_access_identity_list.CloudFrontOriginAccessIdentityList"
    ]
    """<p>The <code>CloudFrontOriginAccessIdentityList</code> type.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ListCloudFrontOriginAccessIdentitiesResult:
    out: ListCloudFrontOriginAccessIdentitiesResult = {}  # type: ignore[typeddict-item]
    child_cloud_front_origin_access_identity_list = el.find(
        "CloudFrontOriginAccessIdentityList"
    )
    if child_cloud_front_origin_access_identity_list is not None:
        import capo_cloudfront.types.cloud_front_origin_access_identity_list

        out["cloud_front_origin_access_identity_list"] = (
            capo_cloudfront.types.cloud_front_origin_access_identity_list._deserialize_xml(
                child_cloud_front_origin_access_identity_list
            )
        )
    return out
