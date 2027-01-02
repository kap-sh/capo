"""Generated from Smithy shape ``com.amazonaws.s3#InputSerialization``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.compression_type
    import capo_s3.types.csv_input
    import capo_s3.types.json_input
    import capo_s3.types.parquet_input


class InputSerialization(TypedDict, closed=True):
    csv: NotRequired["capo_s3.types.csv_input.CSVInput"]
    """<p>Describes the serialization of a CSV-encoded object.</p>"""
    compression_type: NotRequired["capo_s3.types.compression_type.CompressionType"]
    """<p>Specifies object's compression format. Valid values: NONE, GZIP, BZIP2. Default Value: NONE.</p>"""
    json: NotRequired["capo_s3.types.json_input.JSONInput"]
    """<p>Specifies JSON as object's input serialization format.</p>"""
    parquet: NotRequired["capo_s3.types.parquet_input.ParquetInput"]
    """<p>Specifies Parquet as object's input serialization format.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: InputSerialization, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    if "csv" in value:
        import capo_s3.types.csv_input

        capo_s3.types.csv_input._serialize_xml(value["csv"], el, "CSV")
    if "compression_type" in value:
        import capo_s3.types.compression_type

        capo_s3.types.compression_type._serialize_xml(
            value["compression_type"], el, "CompressionType"
        )
    if "json" in value:
        import capo_s3.types.json_input

        capo_s3.types.json_input._serialize_xml(value["json"], el, "JSON")
    if "parquet" in value:
        import capo_s3.types.parquet_input

        capo_s3.types.parquet_input._serialize_xml(value["parquet"], el, "Parquet")
