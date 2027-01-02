"""Generated from Smithy shape ``com.amazonaws.glue#AuditContext``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.audit_column_names_list
    import capo_glue.types.audit_context_string
    import capo_glue.types.nullable_boolean


class AuditContext(TypedDict, closed=True):
    additional_audit_context: NotRequired[
        "capo_glue.types.audit_context_string.AuditContextString"
    ]
    """<p>A string containing the additional audit context information.</p>"""
    requested_columns: NotRequired[
        "capo_glue.types.audit_column_names_list.AuditColumnNamesList"
    ]
    """<p>The requested columns for audit.</p>"""
    all_columns_requested: NotRequired[
        "capo_glue.types.nullable_boolean.NullableBoolean"
    ]
    """<p>All columns request for audit.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AuditContext) -> dict:
    out: dict = {}
    if "additional_audit_context" in value:
        out["AdditionalAuditContext"] = value["additional_audit_context"]
    if "requested_columns" in value:
        import capo_glue.types.audit_column_names_list

        out["RequestedColumns"] = (
            capo_glue.types.audit_column_names_list._serialize_aws_json_1_1(
                value["requested_columns"]
            )
        )
    if "all_columns_requested" in value:
        out["AllColumnsRequested"] = value["all_columns_requested"]
    return out
