"""Generated from Smithy shape ``com.amazonaws.s3#Grant``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.grantee
    import capo_s3.types.permission


class Grant(TypedDict, closed=True):
    grantee: NotRequired["capo_s3.types.grantee.Grantee"]
    """<p>The person being granted permissions.</p>"""
    permission: NotRequired["capo_s3.types.permission.Permission"]
    """<p>Specifies the permission given to the grantee.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: Grant, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    if "grantee" in value:
        import capo_s3.types.grantee

        capo_s3.types.grantee._serialize_xml(value["grantee"], el, "Grantee")
        el[-1].set("xmlns:xsi", "http://www.w3.org/2001/XMLSchema-instance")
    if "permission" in value:
        import capo_s3.types.permission

        capo_s3.types.permission._serialize_xml(value["permission"], el, "Permission")


def _deserialize_xml(el: Element) -> Grant:
    out: Grant = {}  # type: ignore[typeddict-item]
    child_grantee = el.find("Grantee")
    if child_grantee is not None:
        import capo_s3.types.grantee

        out["grantee"] = capo_s3.types.grantee._deserialize_xml(child_grantee)
    child_permission = el.find("Permission")
    if child_permission is not None:
        import capo_s3.types.permission

        out["permission"] = capo_s3.types.permission._deserialize_xml(child_permission)
    return out
