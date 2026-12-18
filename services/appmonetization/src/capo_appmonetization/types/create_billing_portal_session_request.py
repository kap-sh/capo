"""Generated from Smithy shape ``com.amazonaws.appmonetization#CreateBillingPortalSessionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.client_token
    import capo_appmonetization.types.request_scope
    import capo_appmonetization.types.session_duration_seconds
    import capo_appmonetization.types.url
    import capo_appmonetization.types.user_id


class CreateBillingPortalSessionRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app the portal is for."""
    user_id: "capo_appmonetization.types.user_id.UserId"
    """The ID of the end user the portal is for. Do not include personally identifiable or otherwise sensitive data in this value."""
    return_url: "capo_appmonetization.types.url.Url"
    """A URL in your app. A plan checkout started from the portal doesn't redirect here: after payment, the buyer returns to the portal's My subscription page. Bound into the session and reused for every checkout the buyer launches from the portal."""
    refresh_url: "capo_appmonetization.types.url.Url"
    """A URL in your app. A plan checkout started from the portal doesn't redirect here: if the buyer cancels, they return to the portal's plans page. Bound into the session alongside returnUrl."""
    session_duration_seconds: NotRequired[
        "capo_appmonetization.types.session_duration_seconds.SessionDurationSeconds"
    ]
    """The lifetime of the hosted session, in seconds, counted from this call. Omit to use the service default. It does not set how long billingPortalUrl works; see expiresAt."""
    client_token: NotRequired["capo_appmonetization.types.client_token.ClientToken"]
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request but does not return an error."""
    scope: "capo_appmonetization.types.request_scope.RequestScope"
    """Required. The environment: live or sandbox."""


# --- restJson1 ser/de ---
def serialize_json(value: CreateBillingPortalSessionRequest) -> dict:
    out: dict = {}
    out["returnUrl"] = value["return_url"]
    out["refreshUrl"] = value["refresh_url"]
    if "session_duration_seconds" in value:
        out["sessionDurationSeconds"] = value["session_duration_seconds"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> CreateBillingPortalSessionRequest:
    out: CreateBillingPortalSessionRequest = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("userId") is not None:
        out["user_id"] = data["userId"]
    else:
        out["user_id"] = ""
    if data.get("returnUrl") is not None:
        out["return_url"] = data["returnUrl"]
    else:
        out["return_url"] = ""
    if data.get("refreshUrl") is not None:
        out["refresh_url"] = data["refreshUrl"]
    else:
        out["refresh_url"] = ""
    if data.get("sessionDurationSeconds") is not None:
        out["session_duration_seconds"] = data["sessionDurationSeconds"]
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("scope") is not None:
        import capo_appmonetization.types.request_scope

        out["scope"] = capo_appmonetization.types.request_scope.deserialize_json(
            data["scope"]
        )
    else:
        import typing

        out["scope"] = typing.cast(
            "capo_appmonetization.types.request_scope.RequestScope", ""
        )
    return out
