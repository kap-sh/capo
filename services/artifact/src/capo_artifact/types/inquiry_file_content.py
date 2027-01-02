"""Generated from Smithy shape ``com.amazonaws.artifact#InquiryFileContent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_artifact.types.file_section_list


class InquiryFileContent(TypedDict, closed=True):
    file_sections: NotRequired["capo_artifact.types.file_section_list.FileSectionList"]
    """<p>List of file sections/sheets to process.</p>"""
    content: "bytes"
    """<p>Binary content of the uploaded file.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: InquiryFileContent) -> dict:
    out: dict = {}
    if "file_sections" in value:
        import capo_artifact.types.file_section_list

        out["fileSections"] = capo_artifact.types.file_section_list._serialize_json(
            value["file_sections"]
        )
    import capo_artifact.types._prelude.blob

    out["content"] = capo_artifact.types._prelude.blob._serialize_json(value["content"])
    return out
