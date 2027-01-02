"""Generated from Smithy shape ``com.amazonaws.glue#BatchDeleteTableVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.table_version_errors


class BatchDeleteTableVersionResponse(TypedDict, closed=True):
    errors: NotRequired["capo_glue.types.table_version_errors.TableVersionErrors"]
    """<p>A list of errors encountered while trying to delete the specified table versions.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchDeleteTableVersionResponse:
    out: BatchDeleteTableVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Errors") is not None:
        import capo_glue.types.table_version_errors

        out["errors"] = capo_glue.types.table_version_errors._deserialize_aws_json_1_1(
            data["Errors"]
        )
    return out
