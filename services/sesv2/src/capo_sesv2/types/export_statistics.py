"""Generated from Smithy shape ``com.amazonaws.sesv2#ExportStatistics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.exported_records_count
    import capo_sesv2.types.processed_records_count


class ExportStatistics(TypedDict, closed=True):
    processed_records_count: NotRequired[
        "capo_sesv2.types.processed_records_count.ProcessedRecordsCount"
    ]
    """<p>The number of records that were processed to generate the final export file.</p>"""
    exported_records_count: NotRequired[
        "capo_sesv2.types.exported_records_count.ExportedRecordsCount"
    ]
    """<p>The number of records that were exported to the final export file.</p> <p>This value might not be available for all export source types</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExportStatistics:
    out: ExportStatistics = {}  # type: ignore[typeddict-item]
    if data.get("ProcessedRecordsCount") is not None:
        out["processed_records_count"] = data["ProcessedRecordsCount"]
    if data.get("ExportedRecordsCount") is not None:
        out["exported_records_count"] = data["ExportedRecordsCount"]
    return out
