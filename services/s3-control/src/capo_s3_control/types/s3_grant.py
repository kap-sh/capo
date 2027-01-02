"""Generated from Smithy shape ``com.amazonaws.s3control#S3Grant``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3_control.types.s3_grantee
    import capo_s3_control.types.s3_permission


class S3Grant(TypedDict, closed=True):
    grantee: NotRequired["capo_s3_control.types.s3_grantee.S3Grantee"]
    """<p></p>"""
    permission: NotRequired["capo_s3_control.types.s3_permission.S3Permission"]
    """<p></p>"""


# --- restXml ser/de ---
def _serialize_xml(value: S3Grant, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    if "grantee" in value:
        import capo_s3_control.types.s3_grantee

        capo_s3_control.types.s3_grantee._serialize_xml(value["grantee"], el, "Grantee")
    if "permission" in value:
        import capo_s3_control.types.s3_permission

        capo_s3_control.types.s3_permission._serialize_xml(
            value["permission"], el, "Permission"
        )


def _deserialize_xml(el: Element) -> S3Grant:
    out: S3Grant = {}  # type: ignore[typeddict-item]
    child_grantee = el.find("Grantee")
    if child_grantee is not None:
        import capo_s3_control.types.s3_grantee

        out["grantee"] = capo_s3_control.types.s3_grantee._deserialize_xml(
            child_grantee
        )
    child_permission = el.find("Permission")
    if child_permission is not None:
        import capo_s3_control.types.s3_permission

        out["permission"] = capo_s3_control.types.s3_permission._deserialize_xml(
            child_permission
        )
    return out
