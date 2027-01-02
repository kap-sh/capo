"""Generated from Smithy shape ``com.amazonaws.glue#ColumnError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.error_detail
    import capo_glue.types.name_string


class ColumnError(TypedDict, closed=True):
    column_name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The name of the column that failed.</p>"""
    error: NotRequired["capo_glue.types.error_detail.ErrorDetail"]
    """<p>An error message with the reason for the failure of an operation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ColumnError:
    out: ColumnError = {}  # type: ignore[typeddict-item]
    if data.get("ColumnName") is not None:
        out["column_name"] = data["ColumnName"]
    if data.get("Error") is not None:
        import capo_glue.types.error_detail

        out["error"] = capo_glue.types.error_detail._deserialize_aws_json_1_1(
            data["Error"]
        )
    return out
