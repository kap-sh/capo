"""Generated from Smithy shape ``com.amazonaws.s3#DeleteObjectTaggingOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.object_version_id


class DeleteObjectTaggingOutput(TypedDict, closed=True):
    version_id: NotRequired["capo_s3.types.object_version_id.ObjectVersionId"]
    """<p>The versionId of the object the tag-set was removed from.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> DeleteObjectTaggingOutput:
    out: DeleteObjectTaggingOutput = {}  # type: ignore[typeddict-item]
    return out
