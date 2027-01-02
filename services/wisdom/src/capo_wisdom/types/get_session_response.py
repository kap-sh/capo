"""Generated from Smithy shape ``com.amazonaws.wisdom#GetSessionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wisdom.types.session_data


class GetSessionResponse(TypedDict, closed=True):
    session: NotRequired["capo_wisdom.types.session_data.SessionData"]
    """<p>The session.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSessionResponse:
    out: GetSessionResponse = {}  # type: ignore[typeddict-item]
    if data.get("session") is not None:
        import capo_wisdom.types.session_data

        out["session"] = capo_wisdom.types.session_data._deserialize_json(
            data["session"]
        )
    return out
