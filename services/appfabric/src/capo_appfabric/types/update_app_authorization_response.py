"""Generated from Smithy shape ``com.amazonaws.appfabric#UpdateAppAuthorizationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_appfabric.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appfabric.types.app_authorization


class UpdateAppAuthorizationResponse(TypedDict, closed=True):
    app_authorization: "capo_appfabric.types.app_authorization.AppAuthorization"
    """<p>Contains information about an app authorization.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateAppAuthorizationResponse:
    out: UpdateAppAuthorizationResponse = {}  # type: ignore[typeddict-item]
    if data.get("appAuthorization") is not None:
        import capo_appfabric.types.app_authorization

        out["app_authorization"] = (
            capo_appfabric.types.app_authorization._deserialize_json(
                data["appAuthorization"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateAppAuthorizationResponse.app_authorization required"
        )
    return out
