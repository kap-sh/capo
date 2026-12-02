"""Generated from Smithy shape ``com.amazonaws.textract#OutputTextFormatTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_textract.types.output_text_format_type

OutputTextFormatTypes: TypeAlias = list[
    "capo_textract.types.output_text_format_type.OutputTextFormatType"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: OutputTextFormatTypes) -> list:
    import capo_textract.types.output_text_format_type

    out: list = []
    for item in value:
        out.append(
            capo_textract.types.output_text_format_type.serialize_aws_json_1_1(item)
        )
    return out


def deserialize_aws_json_1_1(data: list) -> OutputTextFormatTypes:
    import capo_textract.types.output_text_format_type

    out: OutputTextFormatTypes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_textract.types.output_text_format_type.deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OutputTextFormatTypes) -> list:
    import capo_textract.types.output_text_format_type

    out: list = []
    for item in value:
        out.append(capo_textract.types.output_text_format_type.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> OutputTextFormatTypes:
    import capo_textract.types.output_text_format_type

    out: OutputTextFormatTypes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.output_text_format_type.deserialize_cbor(item))
    return out
