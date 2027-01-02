"""Generated from Smithy shape ``com.amazonaws.textract#OutputTextFormat``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.output_text_format_types


class OutputTextFormat(TypedDict, closed=True):
    types: NotRequired[
        "capo_textract.types.output_text_format_types.OutputTextFormatTypes"
    ]
    """<p>The text formats produced in the extraction output. Each type can appear only once, and <code>CSV</code> can't be the only type.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OutputTextFormat) -> dict:
    out: dict = {}
    if "types" in value:
        import capo_textract.types.output_text_format_types

        out["Types"] = (
            capo_textract.types.output_text_format_types._serialize_aws_json_1_1(
                value["types"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> OutputTextFormat:
    out: OutputTextFormat = {}  # type: ignore[typeddict-item]
    if data.get("Types") is not None:
        import capo_textract.types.output_text_format_types

        out["types"] = (
            capo_textract.types.output_text_format_types._deserialize_aws_json_1_1(
                data["Types"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OutputTextFormat) -> dict:
    out: dict = {}
    if "types" in value:
        import capo_textract.types.output_text_format_types

        out["Types"] = capo_textract.types.output_text_format_types._serialize_cbor(
            value["types"]
        )
    return out


def _deserialize_cbor(data: dict) -> OutputTextFormat:
    out: OutputTextFormat = {}  # type: ignore[typeddict-item]
    if data.get("Types") is not None:
        import capo_textract.types.output_text_format_types

        out["types"] = capo_textract.types.output_text_format_types._deserialize_cbor(
            data["Types"]
        )
    return out
