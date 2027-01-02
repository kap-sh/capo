"""Generated from Smithy shape ``com.amazonaws.s3#RoutingRule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element, SubElement
from capo_s3.errors import DeserializationError

if TYPE_CHECKING:
    import capo_s3.types.condition
    import capo_s3.types.redirect


class RoutingRule(TypedDict, closed=True):
    condition: NotRequired["capo_s3.types.condition.Condition"]
    """<p>A container for describing a condition that must be met for the specified redirect to apply. For example, 1. If request is for pages in the <code>/docs</code> folder, redirect to the <code>/documents</code> folder. 2. If request results in HTTP error 4xx, redirect request to another host where you might process the error.</p>"""
    redirect: "capo_s3.types.redirect.Redirect"
    """<p>Container for redirect information. You can redirect requests to another host, to another page, or with another protocol. In the event of an error, you can specify a different error code to return.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: RoutingRule, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    if "condition" in value:
        import capo_s3.types.condition

        capo_s3.types.condition._serialize_xml(value["condition"], el, "Condition")
    import capo_s3.types.redirect

    capo_s3.types.redirect._serialize_xml(value["redirect"], el, "Redirect")


def _deserialize_xml(el: Element) -> RoutingRule:
    out: RoutingRule = {}  # type: ignore[typeddict-item]
    child_condition = el.find("Condition")
    if child_condition is not None:
        import capo_s3.types.condition

        out["condition"] = capo_s3.types.condition._deserialize_xml(child_condition)
    child_redirect = el.find("Redirect")
    if child_redirect is not None:
        import capo_s3.types.redirect

        out["redirect"] = capo_s3.types.redirect._deserialize_xml(child_redirect)
    else:
        raise DeserializationError("RoutingRule.redirect required")
    return out
