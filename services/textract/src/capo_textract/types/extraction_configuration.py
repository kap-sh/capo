"""Generated from Smithy shape ``com.amazonaws.textract#ExtractionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_textract.errors import DeserializationError

if TYPE_CHECKING:
    import capo_textract.types.bounding_box_configuration
    import capo_textract.types.extraction_granularity
    import capo_textract.types.output_format


class ExtractionConfiguration(TypedDict, closed=True):
    bounding_box: (
        "capo_textract.types.bounding_box_configuration.BoundingBoxConfiguration"
    )
    """<p>Controls whether bounding box geometry is included in the extraction output.</p>"""
    granularity: "capo_textract.types.extraction_granularity.ExtractionGranularity"
    """<p>Controls the granularity levels at which content is extracted.</p>"""
    output_format: "capo_textract.types.output_format.OutputFormat"
    """<p>Controls the format of the extraction output.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ExtractionConfiguration) -> dict:
    out: dict = {}
    import capo_textract.types.bounding_box_configuration

    out["BoundingBox"] = (
        capo_textract.types.bounding_box_configuration.serialize_aws_json_1_1(
            value["bounding_box"]
        )
    )
    import capo_textract.types.extraction_granularity

    out["Granularity"] = (
        capo_textract.types.extraction_granularity.serialize_aws_json_1_1(
            value["granularity"]
        )
    )
    import capo_textract.types.output_format

    out["OutputFormat"] = capo_textract.types.output_format.serialize_aws_json_1_1(
        value["output_format"]
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> ExtractionConfiguration:
    out: ExtractionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("BoundingBox") is not None:
        import capo_textract.types.bounding_box_configuration

        out["bounding_box"] = (
            capo_textract.types.bounding_box_configuration.deserialize_aws_json_1_1(
                data["BoundingBox"]
            )
        )
    else:
        raise DeserializationError("ExtractionConfiguration.bounding_box required")
    if data.get("Granularity") is not None:
        import capo_textract.types.extraction_granularity

        out["granularity"] = (
            capo_textract.types.extraction_granularity.deserialize_aws_json_1_1(
                data["Granularity"]
            )
        )
    else:
        raise DeserializationError("ExtractionConfiguration.granularity required")
    if data.get("OutputFormat") is not None:
        import capo_textract.types.output_format

        out["output_format"] = (
            capo_textract.types.output_format.deserialize_aws_json_1_1(
                data["OutputFormat"]
            )
        )
    else:
        raise DeserializationError("ExtractionConfiguration.output_format required")
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ExtractionConfiguration) -> dict:
    out: dict = {}
    import capo_textract.types.bounding_box_configuration

    out["BoundingBox"] = capo_textract.types.bounding_box_configuration.serialize_cbor(
        value["bounding_box"]
    )
    import capo_textract.types.extraction_granularity

    out["Granularity"] = capo_textract.types.extraction_granularity.serialize_cbor(
        value["granularity"]
    )
    import capo_textract.types.output_format

    out["OutputFormat"] = capo_textract.types.output_format.serialize_cbor(
        value["output_format"]
    )
    return out


def deserialize_cbor(data: dict) -> ExtractionConfiguration:
    out: ExtractionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("BoundingBox") is not None:
        import capo_textract.types.bounding_box_configuration

        out["bounding_box"] = (
            capo_textract.types.bounding_box_configuration.deserialize_cbor(
                data["BoundingBox"]
            )
        )
    else:
        raise DeserializationError("ExtractionConfiguration.bounding_box required")
    if data.get("Granularity") is not None:
        import capo_textract.types.extraction_granularity

        out["granularity"] = (
            capo_textract.types.extraction_granularity.deserialize_cbor(
                data["Granularity"]
            )
        )
    else:
        raise DeserializationError("ExtractionConfiguration.granularity required")
    if data.get("OutputFormat") is not None:
        import capo_textract.types.output_format

        out["output_format"] = capo_textract.types.output_format.deserialize_cbor(
            data["OutputFormat"]
        )
    else:
        raise DeserializationError("ExtractionConfiguration.output_format required")
    return out
