"""Generated from Smithy shape ``com.amazonaws.s3#GetBucketTaggingOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.tag_set


class GetBucketTaggingOutput(TypedDict, closed=True):
    tag_set: "capo_s3.types.tag_set.TagSet"
    """<p>Contains the tag set.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetBucketTaggingOutput:
    out: GetBucketTaggingOutput = {}  # type: ignore[typeddict-item]
    child_tag_set = el.find("TagSet")
    if child_tag_set is not None:
        import capo_s3.types.tag_set

        out["tag_set"] = capo_s3.types.tag_set._deserialize_xml(child_tag_set)
    else:
        out["tag_set"] = []
    return out
