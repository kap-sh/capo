"""Generated from Smithy shape ``com.amazonaws.qbusiness#UpdateUserResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.user_aliases


class UpdateUserResponse(TypedDict, closed=True):
    user_aliases_added: NotRequired["capo_qbusiness.types.user_aliases.UserAliases"]
    """<p>The user aliases that have been to be added to a user id.</p>"""
    user_aliases_updated: NotRequired["capo_qbusiness.types.user_aliases.UserAliases"]
    """<p>The user aliases attached to a user id that have been updated.</p>"""
    user_aliases_deleted: NotRequired["capo_qbusiness.types.user_aliases.UserAliases"]
    """<p>The user aliases that have been deleted from a user id.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateUserResponse:
    out: UpdateUserResponse = {}  # type: ignore[typeddict-item]
    if data.get("userAliasesAdded") is not None:
        import capo_qbusiness.types.user_aliases

        out["user_aliases_added"] = capo_qbusiness.types.user_aliases._deserialize_json(
            data["userAliasesAdded"]
        )
    if data.get("userAliasesUpdated") is not None:
        import capo_qbusiness.types.user_aliases

        out["user_aliases_updated"] = (
            capo_qbusiness.types.user_aliases._deserialize_json(
                data["userAliasesUpdated"]
            )
        )
    if data.get("userAliasesDeleted") is not None:
        import capo_qbusiness.types.user_aliases

        out["user_aliases_deleted"] = (
            capo_qbusiness.types.user_aliases._deserialize_json(
                data["userAliasesDeleted"]
            )
        )
    return out
