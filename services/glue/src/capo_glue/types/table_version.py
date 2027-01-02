"""Generated from Smithy shape ``com.amazonaws.glue#TableVersion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.table
    import capo_glue.types.version_string


class TableVersion(TypedDict, closed=True):
    table: NotRequired["capo_glue.types.table.Table"]
    """<p>The table in question.</p>"""
    version_id: NotRequired["capo_glue.types.version_string.VersionString"]
    """<p>The ID value that identifies this table version. A <code>VersionId</code> is a string representation of an integer. Each version is incremented by 1.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TableVersion:
    out: TableVersion = {}  # type: ignore[typeddict-item]
    if data.get("Table") is not None:
        import capo_glue.types.table

        out["table"] = capo_glue.types.table._deserialize_aws_json_1_1(data["Table"])
    if data.get("VersionId") is not None:
        out["version_id"] = data["VersionId"]
    return out
