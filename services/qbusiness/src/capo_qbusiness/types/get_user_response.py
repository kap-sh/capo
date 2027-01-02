"""Generated from Smithy shape ``com.amazonaws.qbusiness#GetUserResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.user_aliases


class GetUserResponse(TypedDict, closed=True):
    user_aliases: NotRequired["capo_qbusiness.types.user_aliases.UserAliases"]
    """<p>A list of user aliases attached to a user.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetUserResponse:
    out: GetUserResponse = {}  # type: ignore[typeddict-item]
    if data.get("userAliases") is not None:
        import capo_qbusiness.types.user_aliases

        out["user_aliases"] = capo_qbusiness.types.user_aliases._deserialize_json(
            data["userAliases"]
        )
    return out
