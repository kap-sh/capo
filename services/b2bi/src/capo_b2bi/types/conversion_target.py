"""Generated from Smithy shape ``com.amazonaws.b2bi#ConversionTarget``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_b2bi.types.advanced_options
    import capo_b2bi.types.conversion_target_format
    import capo_b2bi.types.conversion_target_format_details
    import capo_b2bi.types.output_sample_file_source


class ConversionTarget(TypedDict, closed=True):
    file_format: "capo_b2bi.types.conversion_target_format.ConversionTargetFormat"
    """<p>Currently, only X12 format is supported.</p>"""
    format_details: NotRequired[
        "capo_b2bi.types.conversion_target_format_details.ConversionTargetFormatDetails"
    ]
    """<p>A structure that contains the formatting details for the conversion target.</p>"""
    output_sample_file: NotRequired[
        "capo_b2bi.types.output_sample_file_source.OutputSampleFileSource"
    ]
    """Customer uses this to provide a sample on what should file look like after conversion X12 EDI use case around this would be discovering the file syntax"""
    advanced_options: NotRequired["capo_b2bi.types.advanced_options.AdvancedOptions"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ConversionTarget) -> dict:
    out: dict = {}
    import capo_b2bi.types.conversion_target_format

    out["fileFormat"] = (
        capo_b2bi.types.conversion_target_format._serialize_aws_json_1_0(
            value["file_format"]
        )
    )
    if "format_details" in value:
        import capo_b2bi.types.conversion_target_format_details

        out["formatDetails"] = (
            capo_b2bi.types.conversion_target_format_details._serialize_aws_json_1_0(
                value["format_details"]
            )
        )
    if "output_sample_file" in value:
        import capo_b2bi.types.output_sample_file_source

        out["outputSampleFile"] = (
            capo_b2bi.types.output_sample_file_source._serialize_aws_json_1_0(
                value["output_sample_file"]
            )
        )
    if "advanced_options" in value:
        import capo_b2bi.types.advanced_options

        out["advancedOptions"] = (
            capo_b2bi.types.advanced_options._serialize_aws_json_1_0(
                value["advanced_options"]
            )
        )
    return out
