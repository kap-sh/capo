"""Generated from Smithy shape ``com.amazonaws.datazone#DataSourceRunLineageSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.lineage_import_status


class DataSourceRunLineageSummary(TypedDict, closed=True):
    import_status: NotRequired[
        "capo_datazone.types.lineage_import_status.LineageImportStatus"
    ]
    """<p>The import status that's part of the run lineage summary of a data source.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataSourceRunLineageSummary:
    out: DataSourceRunLineageSummary = {}  # type: ignore[typeddict-item]
    if data.get("importStatus") is not None:
        import capo_datazone.types.lineage_import_status

        out["import_status"] = (
            capo_datazone.types.lineage_import_status._deserialize_json(
                data["importStatus"]
            )
        )
    return out
