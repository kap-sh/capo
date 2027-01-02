"""Generated from Smithy shape ``com.amazonaws.cloudfront#CloudFrontOriginAccessIdentitySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.cloud_front_origin_access_identity_summary

CloudFrontOriginAccessIdentitySummaryList: TypeAlias = list[
    "capo_cloudfront.types.cloud_front_origin_access_identity_summary.CloudFrontOriginAccessIdentitySummary"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CloudFrontOriginAccessIdentitySummaryList:
    import capo_cloudfront.types.cloud_front_origin_access_identity_summary

    out: CloudFrontOriginAccessIdentitySummaryList = []
    for child in el.findall("CloudFrontOriginAccessIdentitySummary"):
        out.append(
            capo_cloudfront.types.cloud_front_origin_access_identity_summary._deserialize_xml(
                child
            )
        )
    return out


def _deserialize_xml_flat(
    parent: Element, tag: str
) -> CloudFrontOriginAccessIdentitySummaryList:
    import capo_cloudfront.types.cloud_front_origin_access_identity_summary

    out: CloudFrontOriginAccessIdentitySummaryList = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudfront.types.cloud_front_origin_access_identity_summary._deserialize_xml(
                child
            )
        )
    return out
