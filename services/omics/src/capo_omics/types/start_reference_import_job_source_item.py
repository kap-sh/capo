"""Generated from Smithy shape ``com.amazonaws.omics#StartReferenceImportJobSourceItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.reference_description
    import capo_omics.types.reference_name
    import capo_omics.types.s3_uri
    import capo_omics.types.tag_map


class StartReferenceImportJobSourceItem(TypedDict, closed=True):
    source_file: "capo_omics.types.s3_uri.S3Uri"
    """<p>The source file's location in Amazon S3.</p>"""
    name: "capo_omics.types.reference_name.ReferenceName"
    """<p>The source's name.</p>"""
    description: NotRequired[
        "capo_omics.types.reference_description.ReferenceDescription"
    ]
    """<p>The source's description.</p>"""
    tags: NotRequired["capo_omics.types.tag_map.TagMap"]
    """<p>The source's tags.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartReferenceImportJobSourceItem) -> dict:
    out: dict = {}
    out["sourceFile"] = value["source_file"]
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "tags" in value:
        import capo_omics.types.tag_map

        out["tags"] = capo_omics.types.tag_map._serialize_json(value["tags"])
    return out
