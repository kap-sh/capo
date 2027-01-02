"""Generated from Smithy shape ``com.amazonaws.codeartifact#PackageDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeartifact.types.package_format
    import capo_codeartifact.types.package_name
    import capo_codeartifact.types.package_namespace
    import capo_codeartifact.types.package_origin_configuration


class PackageDescription(TypedDict, closed=True):
    format: NotRequired["capo_codeartifact.types.package_format.PackageFormat"]
    """<p>A format that specifies the type of the package.</p>"""
    namespace: NotRequired["capo_codeartifact.types.package_namespace.PackageNamespace"]
    """<p>The namespace of the package. The package component that specifies its namespace depends on its type. For example:</p> <ul> <li> <p> The namespace of a Maven package version is its <code>groupId</code>. </p> </li> <li> <p> The namespace of an npm or Swift package version is its <code>scope</code>. </p> </li> <li> <p>The namespace of a generic package is its <code>namespace</code>.</p> </li> <li> <p> Python, NuGet, Ruby, and Cargo package versions do not contain a corresponding component, package versions of those formats do not have a namespace. </p> </li> </ul>"""
    name: NotRequired["capo_codeartifact.types.package_name.PackageName"]
    """<p>The name of the package.</p>"""
    origin_configuration: NotRequired[
        "capo_codeartifact.types.package_origin_configuration.PackageOriginConfiguration"
    ]
    """<p>The package origin configuration for the package.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PackageDescription:
    out: PackageDescription = {}  # type: ignore[typeddict-item]
    if data.get("format") is not None:
        import capo_codeartifact.types.package_format

        out["format"] = capo_codeartifact.types.package_format._deserialize_json(
            data["format"]
        )
    if data.get("namespace") is not None:
        out["namespace"] = data["namespace"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("originConfiguration") is not None:
        import capo_codeartifact.types.package_origin_configuration

        out["origin_configuration"] = (
            capo_codeartifact.types.package_origin_configuration._deserialize_json(
                data["originConfiguration"]
            )
        )
    return out
