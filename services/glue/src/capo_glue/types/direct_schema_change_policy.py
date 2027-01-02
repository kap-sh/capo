"""Generated from Smithy shape ``com.amazonaws.glue#DirectSchemaChangePolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.boxed_boolean
    import capo_glue.types.enclosed_in_string_property
    import capo_glue.types.update_catalog_behavior


class DirectSchemaChangePolicy(TypedDict, closed=True):
    enable_update_catalog: NotRequired["capo_glue.types.boxed_boolean.BoxedBoolean"]
    """<p>Whether to use the specified update behavior when the crawler finds a changed schema.</p>"""
    update_behavior: NotRequired[
        "capo_glue.types.update_catalog_behavior.UpdateCatalogBehavior"
    ]
    """<p>The update behavior when the crawler finds a changed schema.</p>"""
    table: NotRequired[
        "capo_glue.types.enclosed_in_string_property.EnclosedInStringProperty"
    ]
    """<p>Specifies the table in the database that the schema change policy applies to.</p>"""
    database: NotRequired[
        "capo_glue.types.enclosed_in_string_property.EnclosedInStringProperty"
    ]
    """<p>Specifies the database that the schema change policy applies to.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DirectSchemaChangePolicy) -> dict:
    out: dict = {}
    if "enable_update_catalog" in value:
        out["EnableUpdateCatalog"] = value["enable_update_catalog"]
    if "update_behavior" in value:
        import capo_glue.types.update_catalog_behavior

        out["UpdateBehavior"] = (
            capo_glue.types.update_catalog_behavior._serialize_aws_json_1_1(
                value["update_behavior"]
            )
        )
    if "table" in value:
        out["Table"] = value["table"]
    if "database" in value:
        out["Database"] = value["database"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> DirectSchemaChangePolicy:
    out: DirectSchemaChangePolicy = {}  # type: ignore[typeddict-item]
    if data.get("EnableUpdateCatalog") is not None:
        out["enable_update_catalog"] = data["EnableUpdateCatalog"]
    if data.get("UpdateBehavior") is not None:
        import capo_glue.types.update_catalog_behavior

        out["update_behavior"] = (
            capo_glue.types.update_catalog_behavior._deserialize_aws_json_1_1(
                data["UpdateBehavior"]
            )
        )
    if data.get("Table") is not None:
        out["table"] = data["Table"]
    if data.get("Database") is not None:
        out["database"] = data["Database"]
    return out
