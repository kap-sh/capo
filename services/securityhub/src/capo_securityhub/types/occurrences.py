"""Generated from Smithy shape ``com.amazonaws.securityhub#Occurrences``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.cells
    import capo_securityhub.types.pages
    import capo_securityhub.types.ranges
    import capo_securityhub.types.records


class Occurrences(TypedDict, closed=True):
    line_ranges: NotRequired["capo_securityhub.types.ranges.Ranges"]
    """<p>Occurrences of sensitive data detected in a non-binary text file or a Microsoft Word file. Non-binary text files include files such as HTML, XML, JSON, and TXT files.</p>"""
    offset_ranges: NotRequired["capo_securityhub.types.ranges.Ranges"]
    """<p>Occurrences of sensitive data detected in a binary text file.</p>"""
    pages: NotRequired["capo_securityhub.types.pages.Pages"]
    """<p>Occurrences of sensitive data in an Adobe Portable Document Format (PDF) file.</p>"""
    records: NotRequired["capo_securityhub.types.records.Records"]
    """<p>Occurrences of sensitive data in an Apache Avro object container or an Apache Parquet file.</p>"""
    cells: NotRequired["capo_securityhub.types.cells.Cells"]
    """<p>Occurrences of sensitive data detected in Microsoft Excel workbooks, comma-separated value (CSV) files, or tab-separated value (TSV) files.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Occurrences) -> dict:
    out: dict = {}
    if "line_ranges" in value:
        import capo_securityhub.types.ranges

        out["LineRanges"] = capo_securityhub.types.ranges._serialize_json(
            value["line_ranges"]
        )
    if "offset_ranges" in value:
        import capo_securityhub.types.ranges

        out["OffsetRanges"] = capo_securityhub.types.ranges._serialize_json(
            value["offset_ranges"]
        )
    if "pages" in value:
        import capo_securityhub.types.pages

        out["Pages"] = capo_securityhub.types.pages._serialize_json(value["pages"])
    if "records" in value:
        import capo_securityhub.types.records

        out["Records"] = capo_securityhub.types.records._serialize_json(
            value["records"]
        )
    if "cells" in value:
        import capo_securityhub.types.cells

        out["Cells"] = capo_securityhub.types.cells._serialize_json(value["cells"])
    return out


def _deserialize_json(data: dict) -> Occurrences:
    out: Occurrences = {}  # type: ignore[typeddict-item]
    if data.get("LineRanges") is not None:
        import capo_securityhub.types.ranges

        out["line_ranges"] = capo_securityhub.types.ranges._deserialize_json(
            data["LineRanges"]
        )
    if data.get("OffsetRanges") is not None:
        import capo_securityhub.types.ranges

        out["offset_ranges"] = capo_securityhub.types.ranges._deserialize_json(
            data["OffsetRanges"]
        )
    if data.get("Pages") is not None:
        import capo_securityhub.types.pages

        out["pages"] = capo_securityhub.types.pages._deserialize_json(data["Pages"])
    if data.get("Records") is not None:
        import capo_securityhub.types.records

        out["records"] = capo_securityhub.types.records._deserialize_json(
            data["Records"]
        )
    if data.get("Cells") is not None:
        import capo_securityhub.types.cells

        out["cells"] = capo_securityhub.types.cells._deserialize_json(data["Cells"])
    return out
