"""Generated from Smithy shape ``com.amazonaws.apigatewaymanagementapi#GetConnectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewaymanagementapi.types.__timestamp_iso8601
    import capo_apigatewaymanagementapi.types.identity


class GetConnectionResponse(TypedDict, closed=True):
    connected_at: NotRequired[
        "capo_apigatewaymanagementapi.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The time in ISO 8601 format for when the connection was established.</p>"""
    identity: NotRequired["capo_apigatewaymanagementapi.types.identity.Identity"]
    last_active_at: NotRequired[
        "capo_apigatewaymanagementapi.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The time in ISO 8601 format for when the connection was last active.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetConnectionResponse:
    out: GetConnectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("connectedAt") is not None:
        import capo_apigatewaymanagementapi.types.__timestamp_iso8601

        out["connected_at"] = (
            capo_apigatewaymanagementapi.types.__timestamp_iso8601._deserialize_json(
                data["connectedAt"]
            )
        )
    if data.get("identity") is not None:
        import capo_apigatewaymanagementapi.types.identity

        out["identity"] = capo_apigatewaymanagementapi.types.identity._deserialize_json(
            data["identity"]
        )
    if data.get("lastActiveAt") is not None:
        import capo_apigatewaymanagementapi.types.__timestamp_iso8601

        out["last_active_at"] = (
            capo_apigatewaymanagementapi.types.__timestamp_iso8601._deserialize_json(
                data["lastActiveAt"]
            )
        )
    return out
