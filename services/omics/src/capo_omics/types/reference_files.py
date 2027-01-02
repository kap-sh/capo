"""Generated from Smithy shape ``com.amazonaws.omics#ReferenceFiles``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.file_information


class ReferenceFiles(TypedDict, closed=True):
    source: NotRequired["capo_omics.types.file_information.FileInformation"]
    """<p>The source file's location in Amazon S3.</p>"""
    index: NotRequired["capo_omics.types.file_information.FileInformation"]
    """<p>The files' index.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReferenceFiles:
    out: ReferenceFiles = {}  # type: ignore[typeddict-item]
    if data.get("source") is not None:
        import capo_omics.types.file_information

        out["source"] = capo_omics.types.file_information._deserialize_json(
            data["source"]
        )
    if data.get("index") is not None:
        import capo_omics.types.file_information

        out["index"] = capo_omics.types.file_information._deserialize_json(
            data["index"]
        )
    return out
