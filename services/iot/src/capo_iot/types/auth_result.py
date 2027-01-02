"""Generated from Smithy shape ``com.amazonaws.iot#AuthResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.allowed
    import capo_iot.types.auth_decision
    import capo_iot.types.auth_info
    import capo_iot.types.denied
    import capo_iot.types.missing_context_values


class AuthResult(TypedDict, closed=True):
    auth_info: NotRequired["capo_iot.types.auth_info.AuthInfo"]
    """<p>Authorization information.</p>"""
    allowed: NotRequired["capo_iot.types.allowed.Allowed"]
    """<p>The policies and statements that allowed the specified action.</p>"""
    denied: NotRequired["capo_iot.types.denied.Denied"]
    """<p>The policies and statements that denied the specified action.</p>"""
    auth_decision: NotRequired["capo_iot.types.auth_decision.AuthDecision"]
    """<p>The final authorization decision of this scenario. Multiple statements are taken into account when determining the authorization decision. An explicit deny statement can override multiple allow statements.</p>"""
    missing_context_values: NotRequired[
        "capo_iot.types.missing_context_values.MissingContextValues"
    ]
    """<p>Contains any missing context values found while evaluating policy.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AuthResult:
    out: AuthResult = {}  # type: ignore[typeddict-item]
    if data.get("authInfo") is not None:
        import capo_iot.types.auth_info

        out["auth_info"] = capo_iot.types.auth_info._deserialize_json(data["authInfo"])
    if data.get("allowed") is not None:
        import capo_iot.types.allowed

        out["allowed"] = capo_iot.types.allowed._deserialize_json(data["allowed"])
    if data.get("denied") is not None:
        import capo_iot.types.denied

        out["denied"] = capo_iot.types.denied._deserialize_json(data["denied"])
    if data.get("authDecision") is not None:
        import capo_iot.types.auth_decision

        out["auth_decision"] = capo_iot.types.auth_decision._deserialize_json(
            data["authDecision"]
        )
    if data.get("missingContextValues") is not None:
        import capo_iot.types.missing_context_values

        out["missing_context_values"] = (
            capo_iot.types.missing_context_values._deserialize_json(
                data["missingContextValues"]
            )
        )
    return out
