"""Generated from Smithy shape ``com.amazonaws.omics#TsvVersionOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.annotation_type
    import capo_omics.types.format_to_header
    import capo_omics.types.schema


class TsvVersionOptions(TypedDict, closed=True):
    annotation_type: NotRequired["capo_omics.types.annotation_type.AnnotationType"]
    """<p> The store version's annotation type. </p>"""
    format_to_header: NotRequired["capo_omics.types.format_to_header.FormatToHeader"]
    """<p> The annotation store version's header key to column name mapping. </p>"""
    schema: NotRequired["capo_omics.types.schema.Schema"]
    """<p> The TSV schema for an annotation store version. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TsvVersionOptions) -> dict:
    out: dict = {}
    if "annotation_type" in value:
        out["annotationType"] = value["annotation_type"]
    if "format_to_header" in value:
        import capo_omics.types.format_to_header

        out["formatToHeader"] = capo_omics.types.format_to_header._serialize_json(
            value["format_to_header"]
        )
    if "schema" in value:
        import capo_omics.types.schema

        out["schema"] = capo_omics.types.schema._serialize_json(value["schema"])
    return out


def _deserialize_json(data: dict) -> TsvVersionOptions:
    out: TsvVersionOptions = {}  # type: ignore[typeddict-item]
    if data.get("annotationType") is not None:
        out["annotation_type"] = data["annotationType"]
    if data.get("formatToHeader") is not None:
        import capo_omics.types.format_to_header

        out["format_to_header"] = capo_omics.types.format_to_header._deserialize_json(
            data["formatToHeader"]
        )
    if data.get("schema") is not None:
        import capo_omics.types.schema

        out["schema"] = capo_omics.types.schema._deserialize_json(data["schema"])
    return out
