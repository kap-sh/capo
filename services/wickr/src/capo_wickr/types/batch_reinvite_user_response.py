"""Generated from Smithy shape ``com.amazonaws.wickr#BatchReinviteUserResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.batch_user_error_response_items
    import capo_wickr.types.batch_user_success_response_items
    import capo_wickr.types.generic_string


class BatchReinviteUserResponse(TypedDict, closed=True):
    message: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>A message indicating the overall result of the batch reinvitation operation.</p>"""
    successful: NotRequired[
        "capo_wickr.types.batch_user_success_response_items.BatchUserSuccessResponseItems"
    ]
    """<p>A list of user IDs that were successfully reinvited.</p>"""
    failed: NotRequired[
        "capo_wickr.types.batch_user_error_response_items.BatchUserErrorResponseItems"
    ]
    """<p>A list of reinvitation attempts that failed, including error details explaining why each user could not be reinvited.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchReinviteUserResponse:
    out: BatchReinviteUserResponse = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("successful") is not None:
        import capo_wickr.types.batch_user_success_response_items

        out["successful"] = (
            capo_wickr.types.batch_user_success_response_items._deserialize_json(
                data["successful"]
            )
        )
    if data.get("failed") is not None:
        import capo_wickr.types.batch_user_error_response_items

        out["failed"] = (
            capo_wickr.types.batch_user_error_response_items._deserialize_json(
                data["failed"]
            )
        )
    return out
