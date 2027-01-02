"""Generated from Smithy shape ``com.amazonaws.codecatalyst#CreateAccessTokenRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecatalyst.types.access_token_name
    import capo_codecatalyst.types.timestamp


class CreateAccessTokenRequest(TypedDict, closed=True):
    name: "capo_codecatalyst.types.access_token_name.AccessTokenName"
    """<p>The friendly name of the personal access token.</p>"""
    expires_time: NotRequired["capo_codecatalyst.types.timestamp.Timestamp"]
    """<p>The date and time the personal access token expires, in coordinated universal time (UTC) timestamp format as specified in <a href="https://www.rfc-editor.org/rfc/rfc3339#section-5.6">RFC 3339</a>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateAccessTokenRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "expires_time" in value:
        import capo_codecatalyst._protocol.serialize

        out["expiresTime"] = capo_codecatalyst._protocol.serialize.fmt_date_time(
            value["expires_time"]
        )
    return out
