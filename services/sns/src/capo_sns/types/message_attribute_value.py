"""Generated from Smithy shape ``com.amazonaws.sns#MessageAttributeValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sns.types.binary
    import capo_sns.types.string


class MessageAttributeValue(TypedDict, closed=True):
    data_type: "capo_sns.types.string.String"
    """<p>Amazon SNS supports the following logical data types: String, String.Array, Number, and Binary. For more information, see <a href="https://docs.aws.amazon.com/sns/latest/dg/SNSMessageAttributes.html#SNSMessageAttributes.DataTypes">Message Attribute Data Types</a>.</p>"""
    string_value: NotRequired["capo_sns.types.string.String"]
    """<p>Strings are Unicode with UTF8 binary encoding. For a list of code values, see <a href="https://en.wikipedia.org/wiki/ASCII#ASCII_printable_characters">ASCII Printable Characters</a>.</p>"""
    binary_value: NotRequired["capo_sns.types.binary.Binary"]
    """<p>Binary type attributes can store any binary data, for example, compressed data, encrypted data, or images.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: MessageAttributeValue, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}DataType", str(value["data_type"])))
    if "string_value" in value:
        pairs.append((f"{key_prefix}StringValue", str(value["string_value"])))
    if "binary_value" in value:
        import capo_sns.types.binary

        capo_sns.types.binary._serialize_query(
            value["binary_value"], pairs, f"{key_prefix}BinaryValue"
        )
