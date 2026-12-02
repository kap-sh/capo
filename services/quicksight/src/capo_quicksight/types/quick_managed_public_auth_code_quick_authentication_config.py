"""Generated from Smithy shape ``com.amazonaws.quicksight#QuickManagedPublicAuthCodeQuickAuthenticationConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.o_auth_application_client_id
    import capo_quicksight.types.redirect_uri_list


class QuickManagedPublicAuthCodeQuickAuthenticationConfig(TypedDict, closed=True):
    redirect_uris: "capo_quicksight.types.redirect_uri_list.RedirectUriList"
    """<p>The OAuth 2.0 redirect URIs of the client.</p>"""
    client_id: (
        "capo_quicksight.types.o_auth_application_client_id.OAuthApplicationClientId"
    )
    """<p>The OAuth 2.0 client ID.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: QuickManagedPublicAuthCodeQuickAuthenticationConfig) -> dict:
    out: dict = {}
    import capo_quicksight.types.redirect_uri_list

    out["RedirectUris"] = capo_quicksight.types.redirect_uri_list.serialize_json(
        value["redirect_uris"]
    )
    out["ClientId"] = value["client_id"]
    return out


def deserialize_json(data: dict) -> QuickManagedPublicAuthCodeQuickAuthenticationConfig:
    out: QuickManagedPublicAuthCodeQuickAuthenticationConfig = {}  # type: ignore[typeddict-item]
    if data.get("RedirectUris") is not None:
        import capo_quicksight.types.redirect_uri_list

        out["redirect_uris"] = capo_quicksight.types.redirect_uri_list.deserialize_json(
            data["RedirectUris"]
        )
    else:
        out["redirect_uris"] = []
    if data.get("ClientId") is not None:
        out["client_id"] = data["ClientId"]
    else:
        out["client_id"] = ""
    return out
