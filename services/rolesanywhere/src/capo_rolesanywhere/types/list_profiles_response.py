"""Generated from Smithy shape ``com.amazonaws.rolesanywhere#ListProfilesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rolesanywhere.types.profile_details


class ListProfilesResponse(TypedDict, closed=True):
    next_token: NotRequired["str"]
    """<p>A token that indicates where the output should continue from, if a previous request did not show all results. To get the next results, make the request again with this value.</p>"""
    profiles: NotRequired["capo_rolesanywhere.types.profile_details.ProfileDetails"]
    """<p>A list of profiles.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListProfilesResponse:
    out: ListProfilesResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("profiles") is not None:
        import capo_rolesanywhere.types.profile_details

        out["profiles"] = capo_rolesanywhere.types.profile_details._deserialize_json(
            data["profiles"]
        )
    return out
