"""Generated from Smithy shape ``com.amazonaws.b2bi#UpdateTransformerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_b2bi.types.edi_type
    import capo_b2bi.types.file_format
    import capo_b2bi.types.file_location
    import capo_b2bi.types.input_conversion
    import capo_b2bi.types.mapping
    import capo_b2bi.types.mapping_template
    import capo_b2bi.types.output_conversion
    import capo_b2bi.types.sample_documents
    import capo_b2bi.types.transformer_id
    import capo_b2bi.types.transformer_name
    import capo_b2bi.types.transformer_status


class UpdateTransformerRequest(TypedDict, closed=True):
    transformer_id: "capo_b2bi.types.transformer_id.TransformerId"
    """<p>Specifies the system-assigned unique identifier for the transformer.</p>"""
    name: NotRequired["capo_b2bi.types.transformer_name.TransformerName"]
    """<p>Specify a new name for the transformer, if you want to update it.</p>"""
    status: NotRequired["capo_b2bi.types.transformer_status.TransformerStatus"]
    """<p>Specifies the transformer's status. You can update the state of the transformer from <code>inactive</code> to <code>active</code>.</p>"""
    file_format: NotRequired["capo_b2bi.types.file_format.FileFormat"]
    """<p>Specifies that the currently supported file formats for EDI transformations are <code>JSON</code> and <code>XML</code>.</p>"""
    mapping_template: NotRequired["capo_b2bi.types.mapping_template.MappingTemplate"]
    """<p>Specifies the mapping template for the transformer. This template is used to map the parsed EDI file using JSONata or XSLT.</p> <note> <p>This parameter is available for backwards compatibility. Use the <a href="https://docs.aws.amazon.com/b2bi/latest/APIReference/API_Mapping.html">Mapping</a> data type instead.</p> </note>"""
    edi_type: NotRequired["capo_b2bi.types.edi_type.EdiType"]
    """<p>Specifies the details for the EDI standard that is being used for the transformer. Currently, only X12 is supported. X12 is a set of standards and corresponding messages that define specific business documents.</p>"""
    sample_document: NotRequired["capo_b2bi.types.file_location.FileLocation"]
    """<p>Specifies a sample EDI document that is used by a transformer as a guide for processing the EDI data.</p>"""
    input_conversion: NotRequired["capo_b2bi.types.input_conversion.InputConversion"]
    """<p>To update, specify the <code>InputConversion</code> object, which contains the format options for the inbound transformation.</p>"""
    mapping: NotRequired["capo_b2bi.types.mapping.Mapping"]
    """<p>Specify the structure that contains the mapping template and its language (either XSLT or JSONATA).</p>"""
    output_conversion: NotRequired["capo_b2bi.types.output_conversion.OutputConversion"]
    """<p>To update, specify the <code>OutputConversion</code> object, which contains the format options for the outbound transformation.</p>"""
    sample_documents: NotRequired["capo_b2bi.types.sample_documents.SampleDocuments"]
    """<p>Specify a structure that contains the Amazon S3 bucket and an array of the corresponding keys used to identify the location for your sample documents.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdateTransformerRequest) -> dict:
    out: dict = {}
    out["transformerId"] = value["transformer_id"]
    if "name" in value:
        out["name"] = value["name"]
    if "status" in value:
        import capo_b2bi.types.transformer_status

        out["status"] = capo_b2bi.types.transformer_status._serialize_aws_json_1_0(
            value["status"]
        )
    if "file_format" in value:
        import capo_b2bi.types.file_format

        out["fileFormat"] = capo_b2bi.types.file_format._serialize_aws_json_1_0(
            value["file_format"]
        )
    if "mapping_template" in value:
        out["mappingTemplate"] = value["mapping_template"]
    if "edi_type" in value:
        import capo_b2bi.types.edi_type

        out["ediType"] = capo_b2bi.types.edi_type._serialize_aws_json_1_0(
            value["edi_type"]
        )
    if "sample_document" in value:
        out["sampleDocument"] = value["sample_document"]
    if "input_conversion" in value:
        import capo_b2bi.types.input_conversion

        out["inputConversion"] = (
            capo_b2bi.types.input_conversion._serialize_aws_json_1_0(
                value["input_conversion"]
            )
        )
    if "mapping" in value:
        import capo_b2bi.types.mapping

        out["mapping"] = capo_b2bi.types.mapping._serialize_aws_json_1_0(
            value["mapping"]
        )
    if "output_conversion" in value:
        import capo_b2bi.types.output_conversion

        out["outputConversion"] = (
            capo_b2bi.types.output_conversion._serialize_aws_json_1_0(
                value["output_conversion"]
            )
        )
    if "sample_documents" in value:
        import capo_b2bi.types.sample_documents

        out["sampleDocuments"] = (
            capo_b2bi.types.sample_documents._serialize_aws_json_1_0(
                value["sample_documents"]
            )
        )
    return out
