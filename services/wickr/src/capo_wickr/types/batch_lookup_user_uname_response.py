"""Generated from Smithy shape ``com.amazonaws.wickr#BatchLookupUserUnameResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.batch_uname_error_response_items
    import capo_wickr.types.batch_uname_success_response_items
    import capo_wickr.types.generic_string


class BatchLookupUserUnameResponse(TypedDict, closed=True):
    message: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>A message indicating the overall result of the batch lookup operation.</p>"""
    successful: NotRequired[
        "capo_wickr.types.batch_uname_success_response_items.BatchUnameSuccessResponseItems"
    ]
    """<p>A list of successfully resolved username hashes with their corresponding email addresses.</p>"""
    failed: NotRequired[
        "capo_wickr.types.batch_uname_error_response_items.BatchUnameErrorResponseItems"
    ]
    """<p>A list of username hash lookup attempts that failed, including error details explaining why each lookup failed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchLookupUserUnameResponse:
    out: BatchLookupUserUnameResponse = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("successful") is not None:
        import capo_wickr.types.batch_uname_success_response_items

        out["successful"] = (
            capo_wickr.types.batch_uname_success_response_items._deserialize_json(
                data["successful"]
            )
        )
    if data.get("failed") is not None:
        import capo_wickr.types.batch_uname_error_response_items

        out["failed"] = (
            capo_wickr.types.batch_uname_error_response_items._deserialize_json(
                data["failed"]
            )
        )
    return out
