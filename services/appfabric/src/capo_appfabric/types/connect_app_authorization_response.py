"""Generated from Smithy shape ``com.amazonaws.appfabric#ConnectAppAuthorizationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_appfabric.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appfabric.types.app_authorization_summary


class ConnectAppAuthorizationResponse(TypedDict, closed=True):
    app_authorization_summary: (
        "capo_appfabric.types.app_authorization_summary.AppAuthorizationSummary"
    )
    """<p>Contains a summary of the app authorization.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConnectAppAuthorizationResponse:
    out: ConnectAppAuthorizationResponse = {}  # type: ignore[typeddict-item]
    if data.get("appAuthorizationSummary") is not None:
        import capo_appfabric.types.app_authorization_summary

        out["app_authorization_summary"] = (
            capo_appfabric.types.app_authorization_summary._deserialize_json(
                data["appAuthorizationSummary"]
            )
        )
    else:
        raise DeserializationError(
            "ConnectAppAuthorizationResponse.app_authorization_summary required"
        )
    return out
