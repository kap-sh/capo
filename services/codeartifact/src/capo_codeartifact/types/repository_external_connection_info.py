"""Generated from Smithy shape ``com.amazonaws.codeartifact#RepositoryExternalConnectionInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeartifact.types.external_connection_name
    import capo_codeartifact.types.external_connection_status
    import capo_codeartifact.types.package_format


class RepositoryExternalConnectionInfo(TypedDict, closed=True):
    external_connection_name: NotRequired[
        "capo_codeartifact.types.external_connection_name.ExternalConnectionName"
    ]
    """<p> The name of the external connection associated with a repository. </p>"""
    package_format: NotRequired["capo_codeartifact.types.package_format.PackageFormat"]
    """<p> The package format associated with a repository's external connection. The valid package formats are: </p> <ul> <li> <p> <code>npm</code>: A Node Package Manager (npm) package. </p> </li> <li> <p> <code>pypi</code>: A Python Package Index (PyPI) package. </p> </li> <li> <p> <code>maven</code>: A Maven package that contains compiled code in a distributable format, such as a JAR file. </p> </li> <li> <p> <code>nuget</code>: A NuGet package. </p> </li> <li> <p> <code>generic</code>: A generic package. </p> </li> <li> <p> <code>ruby</code>: A Ruby package. </p> </li> <li> <p> <code>swift</code>: A Swift package. </p> </li> <li> <p> <code>cargo</code>: A Cargo package. </p> </li> </ul>"""
    status: NotRequired[
        "capo_codeartifact.types.external_connection_status.ExternalConnectionStatus"
    ]
    """<p> The status of the external connection of a repository. There is one valid value, <code>Available</code>. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RepositoryExternalConnectionInfo:
    out: RepositoryExternalConnectionInfo = {}  # type: ignore[typeddict-item]
    if data.get("externalConnectionName") is not None:
        out["external_connection_name"] = data["externalConnectionName"]
    if data.get("packageFormat") is not None:
        import capo_codeartifact.types.package_format

        out["package_format"] = (
            capo_codeartifact.types.package_format._deserialize_json(
                data["packageFormat"]
            )
        )
    if data.get("status") is not None:
        import capo_codeartifact.types.external_connection_status

        out["status"] = (
            capo_codeartifact.types.external_connection_status._deserialize_json(
                data["status"]
            )
        )
    return out
