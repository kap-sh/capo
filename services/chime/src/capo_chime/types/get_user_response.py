"""Generated from Smithy shape ``com.amazonaws.chime#GetUserResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime.types.user


class GetUserResponse(TypedDict, closed=True):
    user: NotRequired["capo_chime.types.user.User"]
    """<p>The user details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetUserResponse:
    out: GetUserResponse = {}  # type: ignore[typeddict-item]
    if data.get("User") is not None:
        import capo_chime.types.user

        out["user"] = capo_chime.types.user._deserialize_json(data["User"])
    return out


def _redact_sensitive(value: GetUserResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "user" in value:
        import capo_chime.types.user

        out["user"] = capo_chime.types.user._redact_sensitive(value["user"])
    return out
