"""Generated from Smithy shape ``com.amazonaws.textract#ExtractionGranularity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.extraction_granularity_types


class ExtractionGranularity(TypedDict, closed=True):
    types: NotRequired[
        "capo_textract.types.extraction_granularity_types.ExtractionGranularityTypes"
    ]
    """<p>The granularity levels at which Amazon Textract extracts content, from the whole document down to individual lines of text. Each type can appear only once.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ExtractionGranularity) -> dict:
    out: dict = {}
    if "types" in value:
        import capo_textract.types.extraction_granularity_types

        out["Types"] = (
            capo_textract.types.extraction_granularity_types._serialize_aws_json_1_1(
                value["types"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ExtractionGranularity:
    out: ExtractionGranularity = {}  # type: ignore[typeddict-item]
    if data.get("Types") is not None:
        import capo_textract.types.extraction_granularity_types

        out["types"] = (
            capo_textract.types.extraction_granularity_types._deserialize_aws_json_1_1(
                data["Types"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ExtractionGranularity) -> dict:
    out: dict = {}
    if "types" in value:
        import capo_textract.types.extraction_granularity_types

        out["Types"] = capo_textract.types.extraction_granularity_types._serialize_cbor(
            value["types"]
        )
    return out


def _deserialize_cbor(data: dict) -> ExtractionGranularity:
    out: ExtractionGranularity = {}  # type: ignore[typeddict-item]
    if data.get("Types") is not None:
        import capo_textract.types.extraction_granularity_types

        out["types"] = (
            capo_textract.types.extraction_granularity_types._deserialize_cbor(
                data["Types"]
            )
        )
    return out
