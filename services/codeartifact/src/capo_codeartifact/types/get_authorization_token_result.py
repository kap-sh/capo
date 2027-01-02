"""Generated from Smithy shape ``com.amazonaws.codeartifact#GetAuthorizationTokenResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeartifact.types.string
    import capo_codeartifact.types.timestamp


class GetAuthorizationTokenResult(TypedDict, closed=True):
    authorization_token: NotRequired["capo_codeartifact.types.string.String"]
    """<p> The returned authentication token. </p>"""
    expiration: NotRequired["capo_codeartifact.types.timestamp.Timestamp"]
    """<p> A timestamp that specifies the date and time the authorization token expires. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAuthorizationTokenResult:
    out: GetAuthorizationTokenResult = {}  # type: ignore[typeddict-item]
    if data.get("authorizationToken") is not None:
        out["authorization_token"] = data["authorizationToken"]
    if data.get("expiration") is not None:
        import capo_codeartifact.types.timestamp

        out["expiration"] = capo_codeartifact.types.timestamp._deserialize_json(
            data["expiration"]
        )
    return out
