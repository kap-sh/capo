"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnableAccessControlRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.access_control_rule
    import capo_amplifygen3.types.access_control_scope
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.client_token
    import capo_amplifygen3.types.environment_name


class EnableAccessControlRequest(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName"
    """<p>The name of the environment.</p>"""
    scope: NotRequired["capo_amplifygen3.types.access_control_scope.AccessControlScope"]
    """<p>The scope that the access control configuration applies to.</p>"""
    rule: NotRequired["capo_amplifygen3.types.access_control_rule.AccessControlRule"]
    """<p>The rule that determines which users are granted access.</p>"""
    client_token: NotRequired["capo_amplifygen3.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: EnableAccessControlRequest) -> dict:
    out: dict = {}
    if "scope" in value:
        import capo_amplifygen3.types.access_control_scope

        out["Scope"] = capo_amplifygen3.types.access_control_scope.serialize_json(
            value["scope"]
        )
    if "rule" in value:
        import capo_amplifygen3.types.access_control_rule

        out["Rule"] = capo_amplifygen3.types.access_control_rule.serialize_json(
            value["rule"]
        )
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> EnableAccessControlRequest:
    out: EnableAccessControlRequest = {}  # type: ignore[typeddict-item]
    if data.get("AppName") is not None:
        out["app_name"] = data["AppName"]
    else:
        out["app_name"] = ""
    if data.get("EnvironmentName") is not None:
        out["environment_name"] = data["EnvironmentName"]
    else:
        out["environment_name"] = ""
    if data.get("Scope") is not None:
        import capo_amplifygen3.types.access_control_scope

        out["scope"] = capo_amplifygen3.types.access_control_scope.deserialize_json(
            data["Scope"]
        )
    if data.get("Rule") is not None:
        import capo_amplifygen3.types.access_control_rule

        out["rule"] = capo_amplifygen3.types.access_control_rule.deserialize_json(
            data["Rule"]
        )
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    return out
