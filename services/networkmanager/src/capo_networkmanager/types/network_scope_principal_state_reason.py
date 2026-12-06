"""Generated from Smithy shape ``com.amazonaws.networkmanager#NetworkScopePrincipalStateReason``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.network_scope_principal_state_reason_code
    import capo_networkmanager.types.server_side_string


class NetworkScopePrincipalStateReason(TypedDict, closed=True):
    code: NotRequired[
        "capo_networkmanager.types.network_scope_principal_state_reason_code.NetworkScopePrincipalStateReasonCode"
    ]
    """<p>A stable code that identifies why the resource is in its current state. Branch on this value rather than on <code>Message</code>.</p>"""
    message: NotRequired[
        "capo_networkmanager.types.server_side_string.ServerSideString"
    ]
    """<p>A human-readable description of the reason, including details such as the action that was denied, the account, or the Region. Don't parse this value to determine state.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: NetworkScopePrincipalStateReason) -> dict:
    out: dict = {}
    if "code" in value:
        import capo_networkmanager.types.network_scope_principal_state_reason_code

        out["Code"] = (
            capo_networkmanager.types.network_scope_principal_state_reason_code.serialize_json(
                value["code"]
            )
        )
    if "message" in value:
        out["Message"] = value["message"]
    return out


def deserialize_json(data: dict) -> NetworkScopePrincipalStateReason:
    out: NetworkScopePrincipalStateReason = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        import capo_networkmanager.types.network_scope_principal_state_reason_code

        out["code"] = (
            capo_networkmanager.types.network_scope_principal_state_reason_code.deserialize_json(
                data["Code"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
