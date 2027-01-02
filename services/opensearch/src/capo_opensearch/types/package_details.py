"""Generated from Smithy shape ``com.amazonaws.opensearch#PackageDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.created_at
    import capo_opensearch.types.engine_version
    import capo_opensearch.types.error_details
    import capo_opensearch.types.last_updated
    import capo_opensearch.types.package_configuration
    import capo_opensearch.types.package_description
    import capo_opensearch.types.package_encryption_options
    import capo_opensearch.types.package_id
    import capo_opensearch.types.package_name
    import capo_opensearch.types.package_owner
    import capo_opensearch.types.package_status
    import capo_opensearch.types.package_type
    import capo_opensearch.types.package_user_list
    import capo_opensearch.types.package_vending_options
    import capo_opensearch.types.package_version
    import capo_opensearch.types.plugin_properties


class PackageDetails(TypedDict, closed=True):
    package_id: NotRequired["capo_opensearch.types.package_id.PackageID"]
    """<p>The unique identifier of the package.</p>"""
    package_name: NotRequired["capo_opensearch.types.package_name.PackageName"]
    """<p>The user-specified name of the package.</p>"""
    package_type: NotRequired["capo_opensearch.types.package_type.PackageType"]
    """<p>The type of package.</p>"""
    package_description: NotRequired[
        "capo_opensearch.types.package_description.PackageDescription"
    ]
    """<p>User-specified description of the package.</p>"""
    package_status: NotRequired["capo_opensearch.types.package_status.PackageStatus"]
    """<p>The current status of the package. The available options are <code>AVAILABLE</code>, <code>COPYING</code>, <code>COPY_FAILED</code>, <code>VALIDATNG</code>, <code>VALIDATION_FAILED</code>, <code>DELETING</code>, and <code>DELETE_FAILED</code>.</p>"""
    created_at: NotRequired["capo_opensearch.types.created_at.CreatedAt"]
    """<p>The timestamp when the package was created.</p>"""
    last_updated_at: NotRequired["capo_opensearch.types.last_updated.LastUpdated"]
    """<p>Date and time when the package was last updated.</p>"""
    available_package_version: NotRequired[
        "capo_opensearch.types.package_version.PackageVersion"
    ]
    """<p>The package version.</p>"""
    error_details: NotRequired["capo_opensearch.types.error_details.ErrorDetails"]
    """<p>Additional information if the package is in an error state. Null otherwise.</p>"""
    engine_version: NotRequired["capo_opensearch.types.engine_version.EngineVersion"]
    """<p>Version of OpenSearch or Elasticsearch, in the format Elasticsearch_X.Y or OpenSearch_X.Y. Defaults to the latest version of OpenSearch.</p>"""
    available_plugin_properties: NotRequired[
        "capo_opensearch.types.plugin_properties.PluginProperties"
    ]
    """<p>If the package is a <code>ZIP-PLUGIN</code> package, additional information about plugin properties.</p>"""
    available_package_configuration: NotRequired[
        "capo_opensearch.types.package_configuration.PackageConfiguration"
    ]
    """<p>This represents the available configuration parameters for the package.</p>"""
    allow_listed_user_list: NotRequired[
        "capo_opensearch.types.package_user_list.PackageUserList"
    ]
    """<p> A list of users who are allowed to view and associate the package. This field is only visible to the owner of a package.</p>"""
    package_owner: NotRequired["capo_opensearch.types.package_owner.PackageOwner"]
    """<p>The owner of the package who is allowed to create and update a package and add users to the package scope.</p>"""
    package_vending_options: NotRequired[
        "capo_opensearch.types.package_vending_options.PackageVendingOptions"
    ]
    """<p>Package Vending Options for a package.</p>"""
    package_encryption_options: NotRequired[
        "capo_opensearch.types.package_encryption_options.PackageEncryptionOptions"
    ]
    """<p>Encryption options for a package.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PackageDetails:
    out: PackageDetails = {}  # type: ignore[typeddict-item]
    if data.get("PackageID") is not None:
        out["package_id"] = data["PackageID"]
    if data.get("PackageName") is not None:
        out["package_name"] = data["PackageName"]
    if data.get("PackageType") is not None:
        import capo_opensearch.types.package_type

        out["package_type"] = capo_opensearch.types.package_type._deserialize_json(
            data["PackageType"]
        )
    if data.get("PackageDescription") is not None:
        out["package_description"] = data["PackageDescription"]
    if data.get("PackageStatus") is not None:
        import capo_opensearch.types.package_status

        out["package_status"] = capo_opensearch.types.package_status._deserialize_json(
            data["PackageStatus"]
        )
    if data.get("CreatedAt") is not None:
        import capo_opensearch.types.created_at

        out["created_at"] = capo_opensearch.types.created_at._deserialize_json(
            data["CreatedAt"]
        )
    if data.get("LastUpdatedAt") is not None:
        import capo_opensearch.types.last_updated

        out["last_updated_at"] = capo_opensearch.types.last_updated._deserialize_json(
            data["LastUpdatedAt"]
        )
    if data.get("AvailablePackageVersion") is not None:
        out["available_package_version"] = data["AvailablePackageVersion"]
    if data.get("ErrorDetails") is not None:
        import capo_opensearch.types.error_details

        out["error_details"] = capo_opensearch.types.error_details._deserialize_json(
            data["ErrorDetails"]
        )
    if data.get("EngineVersion") is not None:
        out["engine_version"] = data["EngineVersion"]
    if data.get("AvailablePluginProperties") is not None:
        import capo_opensearch.types.plugin_properties

        out["available_plugin_properties"] = (
            capo_opensearch.types.plugin_properties._deserialize_json(
                data["AvailablePluginProperties"]
            )
        )
    if data.get("AvailablePackageConfiguration") is not None:
        import capo_opensearch.types.package_configuration

        out["available_package_configuration"] = (
            capo_opensearch.types.package_configuration._deserialize_json(
                data["AvailablePackageConfiguration"]
            )
        )
    if data.get("AllowListedUserList") is not None:
        import capo_opensearch.types.package_user_list

        out["allow_listed_user_list"] = (
            capo_opensearch.types.package_user_list._deserialize_json(
                data["AllowListedUserList"]
            )
        )
    if data.get("PackageOwner") is not None:
        out["package_owner"] = data["PackageOwner"]
    if data.get("PackageVendingOptions") is not None:
        import capo_opensearch.types.package_vending_options

        out["package_vending_options"] = (
            capo_opensearch.types.package_vending_options._deserialize_json(
                data["PackageVendingOptions"]
            )
        )
    if data.get("PackageEncryptionOptions") is not None:
        import capo_opensearch.types.package_encryption_options

        out["package_encryption_options"] = (
            capo_opensearch.types.package_encryption_options._deserialize_json(
                data["PackageEncryptionOptions"]
            )
        )
    return out
