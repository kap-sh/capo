"""Generated from Smithy shape ``com.amazonaws.s3#OutputSerialization``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.csv_output
    import capo_s3.types.json_output


class OutputSerialization(TypedDict, closed=True):
    csv: NotRequired["capo_s3.types.csv_output.CSVOutput"]
    """<p>Describes the serialization of CSV-encoded Select results.</p>"""
    json: NotRequired["capo_s3.types.json_output.JSONOutput"]
    """<p>Specifies JSON as request's output serialization format.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: OutputSerialization, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    if "csv" in value:
        import capo_s3.types.csv_output

        capo_s3.types.csv_output._serialize_xml(value["csv"], el, "CSV")
    if "json" in value:
        import capo_s3.types.json_output

        capo_s3.types.json_output._serialize_xml(value["json"], el, "JSON")
