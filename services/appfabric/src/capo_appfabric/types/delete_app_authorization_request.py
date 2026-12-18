"""Generated from Smithy shape ``com.amazonaws.appfabric#DeleteAppAuthorizationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appfabric.types.identifier


class DeleteAppAuthorizationRequest(TypedDict, closed=True):
    app_bundle_identifier: "capo_appfabric.types.identifier.Identifier"
    """<p>The Amazon Resource Name (ARN) or Universal Unique Identifier (UUID) of the app bundle to use for the request.</p>"""
    app_authorization_identifier: "capo_appfabric.types.identifier.Identifier"
    """<p>The Amazon Resource Name (ARN) or Universal Unique Identifier (UUID) of the app authorization to use for the request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteAppAuthorizationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteAppAuthorizationRequest:
    out: DeleteAppAuthorizationRequest = {}  # type: ignore[typeddict-item]
    if data.get("appBundleIdentifier") is not None:
        out["app_bundle_identifier"] = data["appBundleIdentifier"]
    else:
        out["app_bundle_identifier"] = ""
    if data.get("appAuthorizationIdentifier") is not None:
        out["app_authorization_identifier"] = data["appAuthorizationIdentifier"]
    else:
        out["app_authorization_identifier"] = ""
    return out
