"""Generated from Smithy shape ``com.amazonaws.s3#AccessControlPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.grants
    import capo_s3.types.owner


class AccessControlPolicy(TypedDict, closed=True):
    grants: NotRequired["capo_s3.types.grants.Grants"]
    """<p>A list of grants.</p>"""
    owner: NotRequired["capo_s3.types.owner.Owner"]
    """<p>Container for the bucket owner's display name and ID.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: AccessControlPolicy, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    if "grants" in value:
        import capo_s3.types.grants

        capo_s3.types.grants._serialize_xml(value["grants"], el, "AccessControlList")
    if "owner" in value:
        import capo_s3.types.owner

        capo_s3.types.owner._serialize_xml(value["owner"], el, "Owner")
