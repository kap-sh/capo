"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DeploymentBackend``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.auth_config_document
    import capo_amplifygen3.types.database_config
    import capo_amplifygen3.types.migrations_directory


class DeploymentBackend(TypedDict, closed=True):
    migrations_directory: NotRequired[
        "capo_amplifygen3.types.migrations_directory.MigrationsDirectory"
    ]
    """<p>The directory that contains the migration files, relative to the root of the source.</p>"""
    auth: NotRequired["capo_amplifygen3.types.auth_config_document.AuthConfigDocument"]
    """<p>The authentication settings that the deployment sent to its branch, as a JSON document, whether or not the deployment succeeded.</p>"""
    database: NotRequired["capo_amplifygen3.types.database_config.DatabaseConfig"]
    """<p>The database settings that the deployment sent to its branch, whether or not the deployment succeeded.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeploymentBackend) -> dict:
    out: dict = {}
    if "migrations_directory" in value:
        out["MigrationsDirectory"] = value["migrations_directory"]
    if "auth" in value:
        out["Auth"] = value["auth"]
    if "database" in value:
        import capo_amplifygen3.types.database_config

        out["Database"] = capo_amplifygen3.types.database_config.serialize_json(
            value["database"]
        )
    return out


def deserialize_json(data: dict) -> DeploymentBackend:
    out: DeploymentBackend = {}  # type: ignore[typeddict-item]
    if data.get("MigrationsDirectory") is not None:
        out["migrations_directory"] = data["MigrationsDirectory"]
    if data.get("Auth") is not None:
        out["auth"] = data["Auth"]
    if data.get("Database") is not None:
        import capo_amplifygen3.types.database_config

        out["database"] = capo_amplifygen3.types.database_config.deserialize_json(
            data["Database"]
        )
    return out
