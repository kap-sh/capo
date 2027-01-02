"""Generated from Smithy shape ``com.amazonaws.s3#PutObjectTaggingOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.object_version_id


class PutObjectTaggingOutput(TypedDict, closed=True):
    version_id: NotRequired["capo_s3.types.object_version_id.ObjectVersionId"]
    """<p>The versionId of the object the tag-set was added to.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> PutObjectTaggingOutput:
    out: PutObjectTaggingOutput = {}  # type: ignore[typeddict-item]
    return out
