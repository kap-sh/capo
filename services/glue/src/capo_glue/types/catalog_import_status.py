"""Generated from Smithy shape ``com.amazonaws.glue#CatalogImportStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.boolean
    import capo_glue.types.name_string
    import capo_glue.types.timestamp


class CatalogImportStatus(TypedDict, closed=True):
    import_completed: "capo_glue.types.boolean.Boolean"
    """<p> <code>True</code> if the migration has completed, or <code>False</code> otherwise.</p>"""
    import_time: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The time that the migration was started.</p>"""
    imported_by: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The name of the person who initiated the migration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CatalogImportStatus:
    out: CatalogImportStatus = {}  # type: ignore[typeddict-item]
    if data.get("ImportCompleted") is not None:
        out["import_completed"] = data["ImportCompleted"]
    else:
        out["import_completed"] = False
    if data.get("ImportTime") is not None:
        import capo_glue.types.timestamp

        out["import_time"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["ImportTime"]
        )
    if data.get("ImportedBy") is not None:
        out["imported_by"] = data["ImportedBy"]
    return out
