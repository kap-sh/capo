"""Generated from Smithy shape ``com.amazonaws.glue#ViewValidation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.error_detail
    import capo_glue.types.resource_state
    import capo_glue.types.timestamp
    import capo_glue.types.view_dialect
    import capo_glue.types.view_dialect_version_string
    import capo_glue.types.view_text_string


class ViewValidation(TypedDict, closed=True):
    dialect: NotRequired["capo_glue.types.view_dialect.ViewDialect"]
    """<p>The dialect of the query engine.</p>"""
    dialect_version: NotRequired[
        "capo_glue.types.view_dialect_version_string.ViewDialectVersionString"
    ]
    """<p>The version of the dialect of the query engine. For example, 3.0.0.</p>"""
    view_validation_text: NotRequired["capo_glue.types.view_text_string.ViewTextString"]
    """<p>The <code>SELECT</code> query that defines the view, as provided by the customer.</p>"""
    update_time: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The time of the last update.</p>"""
    state: NotRequired["capo_glue.types.resource_state.ResourceState"]
    """<p>The state of the validation.</p>"""
    error: NotRequired["capo_glue.types.error_detail.ErrorDetail"]
    """<p>An error associated with the validation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ViewValidation:
    out: ViewValidation = {}  # type: ignore[typeddict-item]
    if data.get("Dialect") is not None:
        import capo_glue.types.view_dialect

        out["dialect"] = capo_glue.types.view_dialect._deserialize_aws_json_1_1(
            data["Dialect"]
        )
    if data.get("DialectVersion") is not None:
        out["dialect_version"] = data["DialectVersion"]
    if data.get("ViewValidationText") is not None:
        out["view_validation_text"] = data["ViewValidationText"]
    if data.get("UpdateTime") is not None:
        import capo_glue.types.timestamp

        out["update_time"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["UpdateTime"]
        )
    if data.get("State") is not None:
        import capo_glue.types.resource_state

        out["state"] = capo_glue.types.resource_state._deserialize_aws_json_1_1(
            data["State"]
        )
    if data.get("Error") is not None:
        import capo_glue.types.error_detail

        out["error"] = capo_glue.types.error_detail._deserialize_aws_json_1_1(
            data["Error"]
        )
    return out
