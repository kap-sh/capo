"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateOriginAccessControlResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.origin_access_control
    import capo_cloudfront.types.string


class CreateOriginAccessControlResult(TypedDict, closed=True):
    origin_access_control: NotRequired[
        "capo_cloudfront.types.origin_access_control.OriginAccessControl"
    ]
    """<p>Contains an origin access control.</p>"""
    location: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The URL of the origin access control.</p>"""
    e_tag: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The version identifier for the current version of the origin access control.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CreateOriginAccessControlResult:
    out: CreateOriginAccessControlResult = {}  # type: ignore[typeddict-item]
    child_origin_access_control = el.find("OriginAccessControl")
    if child_origin_access_control is not None:
        import capo_cloudfront.types.origin_access_control

        out["origin_access_control"] = (
            capo_cloudfront.types.origin_access_control._deserialize_xml(
                child_origin_access_control
            )
        )
    return out
