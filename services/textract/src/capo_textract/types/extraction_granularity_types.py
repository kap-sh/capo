"""Generated from Smithy shape ``com.amazonaws.textract#ExtractionGranularityTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_textract.types.extraction_granularity_type

ExtractionGranularityTypes: TypeAlias = list[
    "capo_textract.types.extraction_granularity_type.ExtractionGranularityType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ExtractionGranularityTypes) -> list:
    import capo_textract.types.extraction_granularity_type

    out: list = []
    for item in value:
        out.append(
            capo_textract.types.extraction_granularity_type._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ExtractionGranularityTypes:
    import capo_textract.types.extraction_granularity_type

    out: ExtractionGranularityTypes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_textract.types.extraction_granularity_type._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ExtractionGranularityTypes) -> list:
    import capo_textract.types.extraction_granularity_type

    out: list = []
    for item in value:
        out.append(
            capo_textract.types.extraction_granularity_type._serialize_cbor(item)
        )
    return out


def _deserialize_cbor(data: list) -> ExtractionGranularityTypes:
    import capo_textract.types.extraction_granularity_type

    out: ExtractionGranularityTypes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_textract.types.extraction_granularity_type._deserialize_cbor(item)
        )
    return out
