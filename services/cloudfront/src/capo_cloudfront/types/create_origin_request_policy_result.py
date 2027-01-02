"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateOriginRequestPolicyResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.origin_request_policy
    import capo_cloudfront.types.string


class CreateOriginRequestPolicyResult(TypedDict, closed=True):
    origin_request_policy: NotRequired[
        "capo_cloudfront.types.origin_request_policy.OriginRequestPolicy"
    ]
    """<p>An origin request policy.</p>"""
    location: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The fully qualified URI of the origin request policy just created.</p>"""
    e_tag: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The current version of the origin request policy.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CreateOriginRequestPolicyResult:
    out: CreateOriginRequestPolicyResult = {}  # type: ignore[typeddict-item]
    child_origin_request_policy = el.find("OriginRequestPolicy")
    if child_origin_request_policy is not None:
        import capo_cloudfront.types.origin_request_policy

        out["origin_request_policy"] = (
            capo_cloudfront.types.origin_request_policy._deserialize_xml(
                child_origin_request_policy
            )
        )
    return out
