"""Generated from Smithy shape ``com.amazonaws.omics#AnnotationImportItemSource``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_omics.types.s3_uri


class AnnotationImportItemSource(TypedDict, closed=True):
    source: "capo_omics.types.s3_uri.S3Uri"
    """<p>The source file's location in Amazon S3.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnnotationImportItemSource) -> dict:
    out: dict = {}
    out["source"] = value["source"]
    return out
