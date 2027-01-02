"""Generated from Smithy shape ``com.amazonaws.s3#DeleteObjectAnnotationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.object_version_id
    import capo_s3.types.request_charged


class DeleteObjectAnnotationOutput(TypedDict, closed=True):
    object_version_id: NotRequired["capo_s3.types.object_version_id.ObjectVersionId"]
    """<p>The version ID of the object that the annotation was deleted from.</p>"""
    request_charged: NotRequired["capo_s3.types.request_charged.RequestCharged"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> DeleteObjectAnnotationOutput:
    out: DeleteObjectAnnotationOutput = {}  # type: ignore[typeddict-item]
    return out
