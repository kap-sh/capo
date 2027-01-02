"""Generated from Smithy shape ``com.amazonaws.opensearch#PackageVersionHistory``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.commit_message
    import capo_opensearch.types.created_at
    import capo_opensearch.types.package_configuration
    import capo_opensearch.types.package_version
    import capo_opensearch.types.plugin_properties


class PackageVersionHistory(TypedDict, closed=True):
    package_version: NotRequired["capo_opensearch.types.package_version.PackageVersion"]
    """<p>The package version.</p>"""
    commit_message: NotRequired["capo_opensearch.types.commit_message.CommitMessage"]
    """<p>A message associated with the package version when it was uploaded.</p>"""
    created_at: NotRequired["capo_opensearch.types.created_at.CreatedAt"]
    """<p>The date and time when the package was created.</p>"""
    plugin_properties: NotRequired[
        "capo_opensearch.types.plugin_properties.PluginProperties"
    ]
    """<p>Additional information about plugin properties if the package is a <code>ZIP-PLUGIN</code> package.</p>"""
    package_configuration: NotRequired[
        "capo_opensearch.types.package_configuration.PackageConfiguration"
    ]
    """<p>The configuration details for a specific version of a package.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PackageVersionHistory:
    out: PackageVersionHistory = {}  # type: ignore[typeddict-item]
    if data.get("PackageVersion") is not None:
        out["package_version"] = data["PackageVersion"]
    if data.get("CommitMessage") is not None:
        out["commit_message"] = data["CommitMessage"]
    if data.get("CreatedAt") is not None:
        import capo_opensearch.types.created_at

        out["created_at"] = capo_opensearch.types.created_at._deserialize_json(
            data["CreatedAt"]
        )
    if data.get("PluginProperties") is not None:
        import capo_opensearch.types.plugin_properties

        out["plugin_properties"] = (
            capo_opensearch.types.plugin_properties._deserialize_json(
                data["PluginProperties"]
            )
        )
    if data.get("PackageConfiguration") is not None:
        import capo_opensearch.types.package_configuration

        out["package_configuration"] = (
            capo_opensearch.types.package_configuration._deserialize_json(
                data["PackageConfiguration"]
            )
        )
    return out
