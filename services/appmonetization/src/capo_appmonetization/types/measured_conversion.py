"""Generated from Smithy shape ``com.amazonaws.appmonetization#MeasuredConversion``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.paying_user_count
    import capo_appmonetization.types.user_count


class MeasuredConversion(TypedDict, closed=True):
    paying_users: "capo_appmonetization.types.paying_user_count.PayingUserCount"
    """Users who pay. At most `users`."""
    users: "capo_appmonetization.types.user_count.UserCount"
    """Users of the app."""


# --- restJson1 ser/de ---
def _serialize_json(value: MeasuredConversion) -> dict:
    out: dict = {}
    out["payingUsers"] = value["paying_users"]
    out["users"] = value["users"]
    return out
