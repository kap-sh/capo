"""Generated from Smithy shape ``com.amazonaws.s3#SelectParameters``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.expression
    import capo_s3.types.expression_type
    import capo_s3.types.input_serialization
    import capo_s3.types.output_serialization


class SelectParameters(TypedDict, closed=True):
    input_serialization: "capo_s3.types.input_serialization.InputSerialization"
    """<p>Describes the serialization format of the object.</p>"""
    expression_type: "capo_s3.types.expression_type.ExpressionType"
    """<p>The type of the provided expression (for example, SQL).</p>"""
    expression: "capo_s3.types.expression.Expression"
    """<important> <p>Amazon S3 Select is no longer available to new customers. Existing customers of Amazon S3 Select can continue to use the feature as usual. <a href="http://aws.amazon.com/blogs/storage/how-to-optimize-querying-your-data-in-amazon-s3/">Learn more</a> </p> </important> <p>The expression that is used to query the object.</p>"""
    output_serialization: "capo_s3.types.output_serialization.OutputSerialization"
    """<p>Describes how the results of the Select job are serialized.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: SelectParameters, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    import capo_s3.types.input_serialization

    capo_s3.types.input_serialization._serialize_xml(
        value["input_serialization"], el, "InputSerialization"
    )
    import capo_s3.types.expression_type

    capo_s3.types.expression_type._serialize_xml(
        value["expression_type"], el, "ExpressionType"
    )
    SubElement(el, "Expression").text = str(value["expression"])
    import capo_s3.types.output_serialization

    capo_s3.types.output_serialization._serialize_xml(
        value["output_serialization"], el, "OutputSerialization"
    )
