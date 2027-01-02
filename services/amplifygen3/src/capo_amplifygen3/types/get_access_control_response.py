"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GetAccessControlResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_amplifygen3.types.access_control_rule
    import capo_amplifygen3.types.access_control_scope
    import capo_amplifygen3.types.access_control_status
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.environment_name
    import capo_amplifygen3.types.provider_type


class GetAccessControlResponse(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName"
    """<p>The name of the environment.</p>"""
    provider_type: NotRequired["capo_amplifygen3.types.provider_type.ProviderType"]
    """<p>The type of identity provider.</p>"""
    scope: NotRequired["capo_amplifygen3.types.access_control_scope.AccessControlScope"]
    """<p>The scope that the access control configuration applies to.</p>"""
    rule: NotRequired["capo_amplifygen3.types.access_control_rule.AccessControlRule"]
    """<p>The rule that determines which users are granted access.</p>"""
    status: "capo_amplifygen3.types.access_control_status.AccessControlStatus"
    """<p>The status of the access control configuration.</p>"""
    status_reason: NotRequired["str"]
    """<p>The reason for the status.</p>"""
    enabled_at: NotRequired["datetime.datetime"]
    """<p>The time at which access control was enabled for the environment.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The time at which the access control configuration was last updated. The value is in ISO-8601 format.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAccessControlResponse:
    out: GetAccessControlResponse = {}  # type: ignore[typeddict-item]
    if data.get("AppName") is not None:
        out["app_name"] = data["AppName"]
    else:
        out["app_name"] = ""
    if data.get("EnvironmentName") is not None:
        out["environment_name"] = data["EnvironmentName"]
    else:
        out["environment_name"] = ""
    if data.get("ProviderType") is not None:
        import capo_amplifygen3.types.provider_type

        out["provider_type"] = capo_amplifygen3.types.provider_type._deserialize_json(
            data["ProviderType"]
        )
    if data.get("Scope") is not None:
        import capo_amplifygen3.types.access_control_scope

        out["scope"] = capo_amplifygen3.types.access_control_scope._deserialize_json(
            data["Scope"]
        )
    if data.get("Rule") is not None:
        import capo_amplifygen3.types.access_control_rule

        out["rule"] = capo_amplifygen3.types.access_control_rule._deserialize_json(
            data["Rule"]
        )
    if data.get("Status") is not None:
        import capo_amplifygen3.types.access_control_status

        out["status"] = capo_amplifygen3.types.access_control_status._deserialize_json(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_amplifygen3.types.access_control_status.AccessControlStatus", ""
        )
    if data.get("StatusReason") is not None:
        out["status_reason"] = data["StatusReason"]
    if data.get("EnabledAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["enabled_at"] = capo_amplifygen3.types._prelude.timestamp._deserialize_json(
            data["EnabledAt"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["updated_at"] = capo_amplifygen3.types._prelude.timestamp._deserialize_json(
            data["UpdatedAt"]
        )
    return out
