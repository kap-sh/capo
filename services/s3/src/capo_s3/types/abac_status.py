"""Generated from Smithy shape ``com.amazonaws.s3#AbacStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.bucket_abac_status


class AbacStatus(TypedDict, closed=True):
    status: NotRequired["capo_s3.types.bucket_abac_status.BucketAbacStatus"]
    """<p>The ABAC status of the general purpose bucket. </p>"""


# --- restXml ser/de ---
def _serialize_xml(value: AbacStatus, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    if "status" in value:
        import capo_s3.types.bucket_abac_status

        capo_s3.types.bucket_abac_status._serialize_xml(value["status"], el, "Status")


def _deserialize_xml(el: Element) -> AbacStatus:
    out: AbacStatus = {}  # type: ignore[typeddict-item]
    child_status = el.find("Status")
    if child_status is not None:
        import capo_s3.types.bucket_abac_status

        out["status"] = capo_s3.types.bucket_abac_status._deserialize_xml(child_status)
    return out
