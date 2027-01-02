"""Generated from Smithy shape ``com.amazonaws.b2bi#TestParsingRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_b2bi.types.advanced_options
    import capo_b2bi.types.edi_type
    import capo_b2bi.types.file_format
    import capo_b2bi.types.s3_location


class TestParsingRequest(TypedDict, closed=True):
    input_file: "capo_b2bi.types.s3_location.S3Location"
    """<p>Specifies an <code>S3Location</code> object, which contains the Amazon S3 bucket and prefix for the location of the input file.</p>"""
    file_format: "capo_b2bi.types.file_format.FileFormat"
    """<p>Specifies that the currently supported file formats for EDI transformations are <code>JSON</code> and <code>XML</code>.</p>"""
    edi_type: "capo_b2bi.types.edi_type.EdiType"
    """<p>Specifies the details for the EDI standard that is being used for the transformer. Currently, only X12 is supported. X12 is a set of standards and corresponding messages that define specific business documents.</p>"""
    advanced_options: NotRequired["capo_b2bi.types.advanced_options.AdvancedOptions"]
    """<p>Specifies advanced options for parsing the input EDI file. These options allow for more granular control over the parsing process, including split options for X12 files.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TestParsingRequest) -> dict:
    out: dict = {}
    import capo_b2bi.types.s3_location

    out["inputFile"] = capo_b2bi.types.s3_location._serialize_aws_json_1_0(
        value["input_file"]
    )
    import capo_b2bi.types.file_format

    out["fileFormat"] = capo_b2bi.types.file_format._serialize_aws_json_1_0(
        value["file_format"]
    )
    import capo_b2bi.types.edi_type

    out["ediType"] = capo_b2bi.types.edi_type._serialize_aws_json_1_0(value["edi_type"])
    if "advanced_options" in value:
        import capo_b2bi.types.advanced_options

        out["advancedOptions"] = (
            capo_b2bi.types.advanced_options._serialize_aws_json_1_0(
                value["advanced_options"]
            )
        )
    return out
