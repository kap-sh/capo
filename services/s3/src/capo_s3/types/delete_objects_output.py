"""Generated from Smithy shape ``com.amazonaws.s3#DeleteObjectsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.deleted_objects
    import capo_s3.types.errors
    import capo_s3.types.request_charged


class DeleteObjectsOutput(TypedDict, closed=True):
    deleted: NotRequired["capo_s3.types.deleted_objects.DeletedObjects"]
    """<p>Container element for a successful delete. It identifies the object that was successfully deleted.</p>"""
    request_charged: NotRequired["capo_s3.types.request_charged.RequestCharged"]
    errors: NotRequired["capo_s3.types.errors.Errors"]
    """<p>Container for a failed delete action that describes the object that Amazon S3 attempted to delete and the error it encountered.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> DeleteObjectsOutput:
    out: DeleteObjectsOutput = {}  # type: ignore[typeddict-item]
    if el.find("Deleted") is not None:
        import capo_s3.types.deleted_objects

        out["deleted"] = capo_s3.types.deleted_objects._deserialize_xml_flat(
            el, "Deleted"
        )
    if el.find("Error") is not None:
        import capo_s3.types.errors

        out["errors"] = capo_s3.types.errors._deserialize_xml_flat(el, "Error")
    return out
