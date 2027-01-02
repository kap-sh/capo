"""Generated from Smithy shape ``com.amazonaws.glue#UpdateTableOptimizerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.catalog_id_string
    import capo_glue.types.name_string
    import capo_glue.types.table_optimizer_configuration
    import capo_glue.types.table_optimizer_type


class UpdateTableOptimizerRequest(TypedDict, closed=True):
    catalog_id: "capo_glue.types.catalog_id_string.CatalogIdString"
    """<p>The Catalog ID of the table.</p>"""
    database_name: "capo_glue.types.name_string.NameString"
    """<p>The name of the database in the catalog in which the table resides.</p>"""
    table_name: "capo_glue.types.name_string.NameString"
    """<p>The name of the table.</p>"""
    type: "capo_glue.types.table_optimizer_type.TableOptimizerType"
    """<p>The type of table optimizer.</p>"""
    table_optimizer_configuration: (
        "capo_glue.types.table_optimizer_configuration.TableOptimizerConfiguration"
    )
    """<p>A <code>TableOptimizerConfiguration</code> object representing the configuration of a table optimizer.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateTableOptimizerRequest) -> dict:
    out: dict = {}
    out["CatalogId"] = value["catalog_id"]
    out["DatabaseName"] = value["database_name"]
    out["TableName"] = value["table_name"]
    import capo_glue.types.table_optimizer_type

    out["Type"] = capo_glue.types.table_optimizer_type._serialize_aws_json_1_1(
        value["type"]
    )
    import capo_glue.types.table_optimizer_configuration

    out["TableOptimizerConfiguration"] = (
        capo_glue.types.table_optimizer_configuration._serialize_aws_json_1_1(
            value["table_optimizer_configuration"]
        )
    )
    return out
