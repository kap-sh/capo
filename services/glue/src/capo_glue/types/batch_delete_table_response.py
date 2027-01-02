"""Generated from Smithy shape ``com.amazonaws.glue#BatchDeleteTableResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.table_errors


class BatchDeleteTableResponse(TypedDict, closed=True):
    errors: NotRequired["capo_glue.types.table_errors.TableErrors"]
    """<p>A list of errors encountered in attempting to delete the specified tables.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchDeleteTableResponse:
    out: BatchDeleteTableResponse = {}  # type: ignore[typeddict-item]
    if data.get("Errors") is not None:
        import capo_glue.types.table_errors

        out["errors"] = capo_glue.types.table_errors._deserialize_aws_json_1_1(
            data["Errors"]
        )
    return out
