"""Generated from Smithy shape ``com.amazonaws.glue#ViewRepresentation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.name_string
    import capo_glue.types.nullable_boolean
    import capo_glue.types.view_dialect
    import capo_glue.types.view_dialect_version_string
    import capo_glue.types.view_text_string


class ViewRepresentation(TypedDict, closed=True):
    dialect: NotRequired["capo_glue.types.view_dialect.ViewDialect"]
    """<p>The dialect of the query engine.</p>"""
    dialect_version: NotRequired[
        "capo_glue.types.view_dialect_version_string.ViewDialectVersionString"
    ]
    """<p>The version of the dialect of the query engine. For example, 3.0.0.</p>"""
    view_original_text: NotRequired["capo_glue.types.view_text_string.ViewTextString"]
    """<p>The <code>SELECT</code> query provided by the customer during <code>CREATE VIEW DDL</code>. This SQL is not used during a query on a view (<code>ViewExpandedText</code> is used instead). <code>ViewOriginalText</code> is used for cases like <code>SHOW CREATE VIEW</code> where users want to see the original DDL command that created the view.</p>"""
    view_expanded_text: NotRequired["capo_glue.types.view_text_string.ViewTextString"]
    """<p>The expanded SQL for the view. This SQL is used by engines while processing a query on a view. Engines may perform operations during view creation to transform <code>ViewOriginalText</code> to <code>ViewExpandedText</code>. For example:</p> <ul> <li> <p>Fully qualified identifiers: <code>SELECT * from table1 -> SELECT * from db1.table1</code> </p> </li> </ul>"""
    validation_connection: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The name of the connection to be used to validate the specific representation of the view.</p>"""
    is_stale: NotRequired["capo_glue.types.nullable_boolean.NullableBoolean"]
    """<p>Dialects marked as stale are no longer valid and must be updated before they can be queried in their respective query engines.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ViewRepresentation:
    out: ViewRepresentation = {}  # type: ignore[typeddict-item]
    if data.get("Dialect") is not None:
        import capo_glue.types.view_dialect

        out["dialect"] = capo_glue.types.view_dialect._deserialize_aws_json_1_1(
            data["Dialect"]
        )
    if data.get("DialectVersion") is not None:
        out["dialect_version"] = data["DialectVersion"]
    if data.get("ViewOriginalText") is not None:
        out["view_original_text"] = data["ViewOriginalText"]
    if data.get("ViewExpandedText") is not None:
        out["view_expanded_text"] = data["ViewExpandedText"]
    if data.get("ValidationConnection") is not None:
        out["validation_connection"] = data["ValidationConnection"]
    if data.get("IsStale") is not None:
        out["is_stale"] = data["IsStale"]
    return out
