"""Generated from Smithy shape ``com.amazonaws.glue#Database``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.catalog_id_string
    import capo_glue.types.database_identifier
    import capo_glue.types.description_string
    import capo_glue.types.federated_database
    import capo_glue.types.name_string
    import capo_glue.types.parameters_map
    import capo_glue.types.principal_permissions_list
    import capo_glue.types.timestamp
    import capo_glue.types.uri


class Database(TypedDict, closed=True):
    name: "capo_glue.types.name_string.NameString"
    """<p>The name of the database. For Hive compatibility, this is folded to lowercase when it is stored.</p>"""
    description: NotRequired["capo_glue.types.description_string.DescriptionString"]
    """<p>A description of the database.</p>"""
    location_uri: NotRequired["capo_glue.types.uri.URI"]
    """<p>The location of the database (for example, an HDFS path).</p>"""
    parameters: NotRequired["capo_glue.types.parameters_map.ParametersMap"]
    """<p>These key-value pairs define parameters and properties of the database.</p>"""
    create_time: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The time at which the metadata database was created in the catalog.</p>"""
    create_table_default_permissions: NotRequired[
        "capo_glue.types.principal_permissions_list.PrincipalPermissionsList"
    ]
    """<p>Creates a set of default permissions on the table for principals. Used by Lake Formation. Not used in the normal course of Glue operations.</p>"""
    target_database: NotRequired[
        "capo_glue.types.database_identifier.DatabaseIdentifier"
    ]
    """<p>A <code>DatabaseIdentifier</code> structure that describes a target database for resource linking.</p>"""
    catalog_id: NotRequired["capo_glue.types.catalog_id_string.CatalogIdString"]
    """<p>The ID of the Data Catalog in which the database resides.</p>"""
    federated_database: NotRequired[
        "capo_glue.types.federated_database.FederatedDatabase"
    ]
    """<p>A <code>FederatedDatabase</code> structure that references an entity outside the Glue Data Catalog.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Database:
    out: Database = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("LocationUri") is not None:
        out["location_uri"] = data["LocationUri"]
    if data.get("Parameters") is not None:
        import capo_glue.types.parameters_map

        out["parameters"] = capo_glue.types.parameters_map._deserialize_aws_json_1_1(
            data["Parameters"]
        )
    if data.get("CreateTime") is not None:
        import capo_glue.types.timestamp

        out["create_time"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["CreateTime"]
        )
    if data.get("CreateTableDefaultPermissions") is not None:
        import capo_glue.types.principal_permissions_list

        out["create_table_default_permissions"] = (
            capo_glue.types.principal_permissions_list._deserialize_aws_json_1_1(
                data["CreateTableDefaultPermissions"]
            )
        )
    if data.get("TargetDatabase") is not None:
        import capo_glue.types.database_identifier

        out["target_database"] = (
            capo_glue.types.database_identifier._deserialize_aws_json_1_1(
                data["TargetDatabase"]
            )
        )
    if data.get("CatalogId") is not None:
        out["catalog_id"] = data["CatalogId"]
    if data.get("FederatedDatabase") is not None:
        import capo_glue.types.federated_database

        out["federated_database"] = (
            capo_glue.types.federated_database._deserialize_aws_json_1_1(
                data["FederatedDatabase"]
            )
        )
    return out
