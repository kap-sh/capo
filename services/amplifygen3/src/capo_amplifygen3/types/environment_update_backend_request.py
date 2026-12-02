"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnvironmentUpdateBackendRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.auth_config_document
    import capo_amplifygen3.types.database_config_request
    import capo_amplifygen3.types.database_log_config_request


class EnvironmentUpdateBackendRequest(TypedDict, closed=True):
    auth: NotRequired["capo_amplifygen3.types.auth_config_document.AuthConfigDocument"]
    """<p>The authentication settings for the environment's backend, as a JSON document. If you omit this, the stored settings are unchanged. Specify an empty JSON object ({}) to reset the settings to the defaults.</p>"""
    database: NotRequired[
        "capo_amplifygen3.types.database_config_request.DatabaseConfigRequest"
    ]
    """<p>The database settings for the environment. If you omit this, the stored settings are unchanged. If you specify this, it replaces the stored settings, so a member that you omit uses the plan's default. A value above the limit of the account's plan causes the next deployment to fail, not this request, because the plan can change between the two.</p>"""
    database_log_config: NotRequired[
        "capo_amplifygen3.types.database_log_config_request.DatabaseLogConfigRequest"
    ]
    """<p>The delivery settings for the environment's database logs. If you omit this, the stored settings are unchanged. You can specify this only when the app has a backend, unless the request only turns off delivery destinations.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: EnvironmentUpdateBackendRequest) -> dict:
    out: dict = {}
    if "auth" in value:
        out["Auth"] = value["auth"]
    if "database" in value:
        import capo_amplifygen3.types.database_config_request

        out["Database"] = capo_amplifygen3.types.database_config_request.serialize_json(
            value["database"]
        )
    if "database_log_config" in value:
        import capo_amplifygen3.types.database_log_config_request

        out["DatabaseLogConfig"] = (
            capo_amplifygen3.types.database_log_config_request.serialize_json(
                value["database_log_config"]
            )
        )
    return out


def deserialize_json(data: dict) -> EnvironmentUpdateBackendRequest:
    out: EnvironmentUpdateBackendRequest = {}  # type: ignore[typeddict-item]
    if data.get("Auth") is not None:
        out["auth"] = data["Auth"]
    if data.get("Database") is not None:
        import capo_amplifygen3.types.database_config_request

        out["database"] = (
            capo_amplifygen3.types.database_config_request.deserialize_json(
                data["Database"]
            )
        )
    if data.get("DatabaseLogConfig") is not None:
        import capo_amplifygen3.types.database_log_config_request

        out["database_log_config"] = (
            capo_amplifygen3.types.database_log_config_request.deserialize_json(
                data["DatabaseLogConfig"]
            )
        )
    return out
