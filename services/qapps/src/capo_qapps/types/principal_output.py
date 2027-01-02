"""Generated from Smithy shape ``com.amazonaws.qapps#PrincipalOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qapps.types.user_type


class PrincipalOutput(TypedDict, closed=True):
    user_id: NotRequired["str"]
    """<p>The unique identifier of the user.</p>"""
    user_type: NotRequired["capo_qapps.types.user_type.UserType"]
    """<p>The type of the user.</p>"""
    email: NotRequired["str"]
    """<p>The email address associated with the user.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PrincipalOutput:
    out: PrincipalOutput = {}  # type: ignore[typeddict-item]
    if data.get("userId") is not None:
        out["user_id"] = data["userId"]
    if data.get("userType") is not None:
        import capo_qapps.types.user_type

        out["user_type"] = capo_qapps.types.user_type._deserialize_json(
            data["userType"]
        )
    if data.get("email") is not None:
        out["email"] = data["email"]
    return out
