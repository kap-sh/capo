"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnvironmentBackendConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.auth_config_document
    import capo_amplifygen3.types.database_config_request


class EnvironmentBackendConfigRequest(TypedDict, closed=True):
    auth: NotRequired["capo_amplifygen3.types.auth_config_document.AuthConfigDocument"]
    """<p>The authentication settings for the environment's backend, as a JSON document. A secret value must be a reference to a BACKEND-scoped environment variable, in the form ${env:NAME}. If you omit this, the default settings are used.</p>"""
    database: NotRequired[
        "capo_amplifygen3.types.database_config_request.DatabaseConfigRequest"
    ]
    """<p>The database settings for the environment. If you omit this, the plan's defaults are used. A value above the limit of the account's plan causes the next deployment to fail, not this request, because the plan can change between the two.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: EnvironmentBackendConfigRequest) -> dict:
    out: dict = {}
    if "auth" in value:
        out["Auth"] = value["auth"]
    if "database" in value:
        import capo_amplifygen3.types.database_config_request

        out["Database"] = capo_amplifygen3.types.database_config_request.serialize_json(
            value["database"]
        )
    return out


def deserialize_json(data: dict) -> EnvironmentBackendConfigRequest:
    out: EnvironmentBackendConfigRequest = {}  # type: ignore[typeddict-item]
    if data.get("Auth") is not None:
        out["auth"] = data["Auth"]
    if data.get("Database") is not None:
        import capo_amplifygen3.types.database_config_request

        out["database"] = (
            capo_amplifygen3.types.database_config_request.deserialize_json(
                data["Database"]
            )
        )
    return out
