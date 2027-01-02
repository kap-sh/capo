"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GetIdentityProviderConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.identity_provider_config
    import capo_amplifygen3.types.identity_provider_name
    import capo_amplifygen3.types.identity_provider_status


class GetIdentityProviderConfigResponse(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    identity_provider_name: (
        "capo_amplifygen3.types.identity_provider_name.IdentityProviderName"
    )
    """<p>The name of the identity provider.</p>"""
    identity_provider_config: (
        "capo_amplifygen3.types.identity_provider_config.IdentityProviderConfig"
    )
    """<p>The identity provider configuration.</p>"""
    status: "capo_amplifygen3.types.identity_provider_status.IdentityProviderStatus"
    """<p>The status of the identity provider configuration.</p>"""
    status_reason: NotRequired["str"]
    """<p>The reason for the status.</p>"""
    created_at: "datetime.datetime"
    """<p>The time at which the identity provider configuration was created. The value is in ISO-8601 format.</p>"""
    updated_at: "datetime.datetime"
    """<p>The time at which the identity provider configuration was last updated. The value is in ISO-8601 format.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetIdentityProviderConfigResponse:
    out: GetIdentityProviderConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("AppName") is not None:
        out["app_name"] = data["AppName"]
    else:
        out["app_name"] = ""
    if data.get("IdentityProviderName") is not None:
        out["identity_provider_name"] = data["IdentityProviderName"]
    else:
        out["identity_provider_name"] = ""
    if data.get("IdentityProviderConfig") is not None:
        import capo_amplifygen3.types.identity_provider_config

        out["identity_provider_config"] = (
            capo_amplifygen3.types.identity_provider_config._deserialize_json(
                data["IdentityProviderConfig"]
            )
        )
    else:
        out["identity_provider_config"] = {"$unknown": {"name": ""}}
    if data.get("Status") is not None:
        import capo_amplifygen3.types.identity_provider_status

        out["status"] = (
            capo_amplifygen3.types.identity_provider_status._deserialize_json(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_amplifygen3.types.identity_provider_status.IdentityProviderStatus", ""
        )
    if data.get("StatusReason") is not None:
        out["status_reason"] = data["StatusReason"]
    if data.get("CreatedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["created_at"] = capo_amplifygen3.types._prelude.timestamp._deserialize_json(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("UpdatedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["updated_at"] = capo_amplifygen3.types._prelude.timestamp._deserialize_json(
            data["UpdatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
