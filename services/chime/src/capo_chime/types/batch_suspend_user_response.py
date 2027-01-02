"""Generated from Smithy shape ``com.amazonaws.chime#BatchSuspendUserResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime.types.user_error_list


class BatchSuspendUserResponse(TypedDict, closed=True):
    user_errors: NotRequired["capo_chime.types.user_error_list.UserErrorList"]
    """<p>If the <a>BatchSuspendUser</a> action fails for one or more of the user IDs in the request, a list of the user IDs is returned, along with error codes and error messages.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchSuspendUserResponse:
    out: BatchSuspendUserResponse = {}  # type: ignore[typeddict-item]
    if data.get("UserErrors") is not None:
        import capo_chime.types.user_error_list

        out["user_errors"] = capo_chime.types.user_error_list._deserialize_json(
            data["UserErrors"]
        )
    return out
