"""Generated from Smithy shape ``com.amazonaws.glue#BatchDeleteConnectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.error_by_name
    import capo_glue.types.name_string_list


class BatchDeleteConnectionResponse(TypedDict, closed=True):
    succeeded: NotRequired["capo_glue.types.name_string_list.NameStringList"]
    """<p>A list of names of the connection definitions that were successfully deleted.</p>"""
    errors: NotRequired["capo_glue.types.error_by_name.ErrorByName"]
    """<p>A map of the names of connections that were not successfully deleted to error details.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchDeleteConnectionResponse:
    out: BatchDeleteConnectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Succeeded") is not None:
        import capo_glue.types.name_string_list

        out["succeeded"] = capo_glue.types.name_string_list._deserialize_aws_json_1_1(
            data["Succeeded"]
        )
    if data.get("Errors") is not None:
        import capo_glue.types.error_by_name

        out["errors"] = capo_glue.types.error_by_name._deserialize_aws_json_1_1(
            data["Errors"]
        )
    return out
