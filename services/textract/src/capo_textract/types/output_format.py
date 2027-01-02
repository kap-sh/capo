"""Generated from Smithy shape ``com.amazonaws.textract#OutputFormat``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_textract.errors import DeserializationError

if TYPE_CHECKING:
    import capo_textract.types.output_additional_file_format
    import capo_textract.types.output_text_format


class OutputFormat(TypedDict, closed=True):
    additional_file_format: (
        "capo_textract.types.output_additional_file_format.OutputAdditionalFileFormat"
    )
    """<p>Controls whether an additional file format is produced alongside the primary output.</p>"""
    text_format: "capo_textract.types.output_text_format.OutputTextFormat"
    """<p>Controls the text formats produced in the extraction output.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OutputFormat) -> dict:
    out: dict = {}
    import capo_textract.types.output_additional_file_format

    out["AdditionalFileFormat"] = (
        capo_textract.types.output_additional_file_format._serialize_aws_json_1_1(
            value["additional_file_format"]
        )
    )
    import capo_textract.types.output_text_format

    out["TextFormat"] = capo_textract.types.output_text_format._serialize_aws_json_1_1(
        value["text_format"]
    )
    return out


def _deserialize_aws_json_1_1(data: dict) -> OutputFormat:
    out: OutputFormat = {}  # type: ignore[typeddict-item]
    if data.get("AdditionalFileFormat") is not None:
        import capo_textract.types.output_additional_file_format

        out["additional_file_format"] = (
            capo_textract.types.output_additional_file_format._deserialize_aws_json_1_1(
                data["AdditionalFileFormat"]
            )
        )
    else:
        raise DeserializationError("OutputFormat.additional_file_format required")
    if data.get("TextFormat") is not None:
        import capo_textract.types.output_text_format

        out["text_format"] = (
            capo_textract.types.output_text_format._deserialize_aws_json_1_1(
                data["TextFormat"]
            )
        )
    else:
        raise DeserializationError("OutputFormat.text_format required")
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OutputFormat) -> dict:
    out: dict = {}
    import capo_textract.types.output_additional_file_format

    out["AdditionalFileFormat"] = (
        capo_textract.types.output_additional_file_format._serialize_cbor(
            value["additional_file_format"]
        )
    )
    import capo_textract.types.output_text_format

    out["TextFormat"] = capo_textract.types.output_text_format._serialize_cbor(
        value["text_format"]
    )
    return out


def _deserialize_cbor(data: dict) -> OutputFormat:
    out: OutputFormat = {}  # type: ignore[typeddict-item]
    if data.get("AdditionalFileFormat") is not None:
        import capo_textract.types.output_additional_file_format

        out["additional_file_format"] = (
            capo_textract.types.output_additional_file_format._deserialize_cbor(
                data["AdditionalFileFormat"]
            )
        )
    else:
        raise DeserializationError("OutputFormat.additional_file_format required")
    if data.get("TextFormat") is not None:
        import capo_textract.types.output_text_format

        out["text_format"] = capo_textract.types.output_text_format._deserialize_cbor(
            data["TextFormat"]
        )
    else:
        raise DeserializationError("OutputFormat.text_format required")
    return out
