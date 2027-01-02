"""Generated from Smithy shape ``com.amazonaws.s3control#GetStorageLensConfigurationTaggingResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.storage_lens_tags


class GetStorageLensConfigurationTaggingResult(TypedDict, closed=True):
    tags: NotRequired["capo_s3_control.types.storage_lens_tags.StorageLensTags"]
    """<p>The tags of S3 Storage Lens configuration requested.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetStorageLensConfigurationTaggingResult:
    out: GetStorageLensConfigurationTaggingResult = {}  # type: ignore[typeddict-item]
    child_tags = el.find("Tags")
    if child_tags is not None:
        import capo_s3_control.types.storage_lens_tags

        out["tags"] = capo_s3_control.types.storage_lens_tags._deserialize_xml(
            child_tags
        )
    return out
