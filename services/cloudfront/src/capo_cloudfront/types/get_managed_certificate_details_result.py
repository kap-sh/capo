"""Generated from Smithy shape ``com.amazonaws.cloudfront#GetManagedCertificateDetailsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.managed_certificate_details


class GetManagedCertificateDetailsResult(TypedDict, closed=True):
    managed_certificate_details: NotRequired[
        "capo_cloudfront.types.managed_certificate_details.ManagedCertificateDetails"
    ]
    """<p>Contains details about the CloudFront managed ACM certificate.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetManagedCertificateDetailsResult:
    out: GetManagedCertificateDetailsResult = {}  # type: ignore[typeddict-item]
    child_managed_certificate_details = el.find("ManagedCertificateDetails")
    if child_managed_certificate_details is not None:
        import capo_cloudfront.types.managed_certificate_details

        out["managed_certificate_details"] = (
            capo_cloudfront.types.managed_certificate_details._deserialize_xml(
                child_managed_certificate_details
            )
        )
    return out
