"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnvironmentBackend``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.auth_config_document
    import capo_amplifygen3.types.database_config
    import capo_amplifygen3.types.database_log_config


class EnvironmentBackend(TypedDict, closed=True):
    auth: NotRequired["capo_amplifygen3.types.auth_config_document.AuthConfigDocument"]
    """<p>The authentication settings for the environment's backend, as a JSON document, from the most recent successful CreateEnvironment or UpdateEnvironment request. The settings take effect at the next deployment.</p>"""
    database: NotRequired["capo_amplifygen3.types.database_config.DatabaseConfig"]
    """<p>The database settings for the environment, from the most recent successful CreateEnvironment or UpdateEnvironment request. The settings take effect at the next deployment.</p>"""
    database_log_config: NotRequired[
        "capo_amplifygen3.types.database_log_config.DatabaseLogConfig"
    ]
    """<p>The delivery settings for the environment's database logs.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: EnvironmentBackend) -> dict:
    out: dict = {}
    if "auth" in value:
        out["Auth"] = value["auth"]
    if "database" in value:
        import capo_amplifygen3.types.database_config

        out["Database"] = capo_amplifygen3.types.database_config.serialize_json(
            value["database"]
        )
    if "database_log_config" in value:
        import capo_amplifygen3.types.database_log_config

        out["DatabaseLogConfig"] = (
            capo_amplifygen3.types.database_log_config.serialize_json(
                value["database_log_config"]
            )
        )
    return out


def deserialize_json(data: dict) -> EnvironmentBackend:
    out: EnvironmentBackend = {}  # type: ignore[typeddict-item]
    if data.get("Auth") is not None:
        out["auth"] = data["Auth"]
    if data.get("Database") is not None:
        import capo_amplifygen3.types.database_config

        out["database"] = capo_amplifygen3.types.database_config.deserialize_json(
            data["Database"]
        )
    if data.get("DatabaseLogConfig") is not None:
        import capo_amplifygen3.types.database_log_config

        out["database_log_config"] = (
            capo_amplifygen3.types.database_log_config.deserialize_json(
                data["DatabaseLogConfig"]
            )
        )
    return out
