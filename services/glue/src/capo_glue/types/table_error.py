"""Generated from Smithy shape ``com.amazonaws.glue#TableError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.error_detail
    import capo_glue.types.name_string


class TableError(TypedDict, closed=True):
    table_name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The name of the table. For Hive compatibility, this must be entirely lowercase.</p>"""
    error_detail: NotRequired["capo_glue.types.error_detail.ErrorDetail"]
    """<p>The details about the error.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TableError:
    out: TableError = {}  # type: ignore[typeddict-item]
    if data.get("TableName") is not None:
        out["table_name"] = data["TableName"]
    if data.get("ErrorDetail") is not None:
        import capo_glue.types.error_detail

        out["error_detail"] = capo_glue.types.error_detail._deserialize_aws_json_1_1(
            data["ErrorDetail"]
        )
    return out
