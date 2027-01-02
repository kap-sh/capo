"""Generated from Smithy shape ``com.amazonaws.chime#BatchCreateRoomMembershipResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime.types.member_error_list


class BatchCreateRoomMembershipResponse(TypedDict, closed=True):
    errors: NotRequired["capo_chime.types.member_error_list.MemberErrorList"]
    """<p>If the action fails for one or more of the member IDs in the request, a list of the member IDs is returned, along with error codes and error messages.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchCreateRoomMembershipResponse:
    out: BatchCreateRoomMembershipResponse = {}  # type: ignore[typeddict-item]
    if data.get("Errors") is not None:
        import capo_chime.types.member_error_list

        out["errors"] = capo_chime.types.member_error_list._deserialize_json(
            data["Errors"]
        )
    return out
