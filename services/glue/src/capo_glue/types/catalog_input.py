"""Generated from Smithy shape ``com.amazonaws.glue#CatalogInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.allow_full_table_external_data_access_enum
    import capo_glue.types.catalog_properties
    import capo_glue.types.description_string
    import capo_glue.types.federated_catalog
    import capo_glue.types.overwrite_child_resource_permissions_with_default_enum
    import capo_glue.types.parameters_map
    import capo_glue.types.principal_permissions_list
    import capo_glue.types.target_redshift_catalog


class CatalogInput(TypedDict, closed=True):
    description: NotRequired["capo_glue.types.description_string.DescriptionString"]
    """<p>Description string, not more than 2048 bytes long, matching the URI address multi-line string pattern. A description of the catalog.</p>"""
    federated_catalog: NotRequired["capo_glue.types.federated_catalog.FederatedCatalog"]
    """<p>A <code>FederatedCatalog</code> object. A <code>FederatedCatalog</code> structure that references an entity outside the Glue Data Catalog, for example a Redshift database.</p>"""
    parameters: NotRequired["capo_glue.types.parameters_map.ParametersMap"]
    """<p>A map array of key-value pairs that define the parameters and properties of the catalog.</p>"""
    target_redshift_catalog: NotRequired[
        "capo_glue.types.target_redshift_catalog.TargetRedshiftCatalog"
    ]
    """<p>A <code>TargetRedshiftCatalog</code> object that describes a target catalog for resource linking.</p>"""
    catalog_properties: NotRequired[
        "capo_glue.types.catalog_properties.CatalogProperties"
    ]
    """<p>A <code>CatalogProperties</code> object that specifies data lake access properties and other custom properties.</p>"""
    create_table_default_permissions: NotRequired[
        "capo_glue.types.principal_permissions_list.PrincipalPermissionsList"
    ]
    """<p>An array of <code>PrincipalPermissions</code> objects. Creates a set of default permissions on the table(s) for principals. Used by Amazon Web Services Lake Formation. Typically should be explicitly set as an empty list.</p>"""
    create_database_default_permissions: NotRequired[
        "capo_glue.types.principal_permissions_list.PrincipalPermissionsList"
    ]
    """<p>An array of <code>PrincipalPermissions</code> objects. Creates a set of default permissions on the database(s) for principals. Used by Amazon Web Services Lake Formation. Typically should be explicitly set as an empty list.</p>"""
    allow_full_table_external_data_access: NotRequired[
        "capo_glue.types.allow_full_table_external_data_access_enum.AllowFullTableExternalDataAccessEnum"
    ]
    """<p> Allows third-party engines to access data in Amazon S3 locations that are registered with Lake Formation. </p>"""
    overwrite_child_resource_permissions_with_default: NotRequired[
        "capo_glue.types.overwrite_child_resource_permissions_with_default_enum.OverwriteChildResourcePermissionsWithDefaultEnum"
    ]
    """<p> Overwrites existing Amazon Web Services Lake Formation permissions with <code>CatalogInput$CreateTableDefaultPermissions</code> and <code>CatalogInput$CreateDatabaseDefaultPermissions</code> for all child resources. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CatalogInput) -> dict:
    out: dict = {}
    if "description" in value:
        out["Description"] = value["description"]
    if "federated_catalog" in value:
        import capo_glue.types.federated_catalog

        out["FederatedCatalog"] = (
            capo_glue.types.federated_catalog._serialize_aws_json_1_1(
                value["federated_catalog"]
            )
        )
    if "parameters" in value:
        import capo_glue.types.parameters_map

        out["Parameters"] = capo_glue.types.parameters_map._serialize_aws_json_1_1(
            value["parameters"]
        )
    if "target_redshift_catalog" in value:
        import capo_glue.types.target_redshift_catalog

        out["TargetRedshiftCatalog"] = (
            capo_glue.types.target_redshift_catalog._serialize_aws_json_1_1(
                value["target_redshift_catalog"]
            )
        )
    if "catalog_properties" in value:
        import capo_glue.types.catalog_properties

        out["CatalogProperties"] = (
            capo_glue.types.catalog_properties._serialize_aws_json_1_1(
                value["catalog_properties"]
            )
        )
    if "create_table_default_permissions" in value:
        import capo_glue.types.principal_permissions_list

        out["CreateTableDefaultPermissions"] = (
            capo_glue.types.principal_permissions_list._serialize_aws_json_1_1(
                value["create_table_default_permissions"]
            )
        )
    if "create_database_default_permissions" in value:
        import capo_glue.types.principal_permissions_list

        out["CreateDatabaseDefaultPermissions"] = (
            capo_glue.types.principal_permissions_list._serialize_aws_json_1_1(
                value["create_database_default_permissions"]
            )
        )
    if "allow_full_table_external_data_access" in value:
        import capo_glue.types.allow_full_table_external_data_access_enum

        out["AllowFullTableExternalDataAccess"] = (
            capo_glue.types.allow_full_table_external_data_access_enum._serialize_aws_json_1_1(
                value["allow_full_table_external_data_access"]
            )
        )
    if "overwrite_child_resource_permissions_with_default" in value:
        import capo_glue.types.overwrite_child_resource_permissions_with_default_enum

        out["OverwriteChildResourcePermissionsWithDefault"] = (
            capo_glue.types.overwrite_child_resource_permissions_with_default_enum._serialize_aws_json_1_1(
                value["overwrite_child_resource_permissions_with_default"]
            )
        )
    return out
