"""Generated from Smithy shape ``com.amazonaws.rolesanywhere#ProfileDetailResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rolesanywhere.types.profile_detail


class ProfileDetailResponse(TypedDict, closed=True):
    profile: NotRequired["capo_rolesanywhere.types.profile_detail.ProfileDetail"]
    """<p>The state of the profile after a read or write operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProfileDetailResponse:
    out: ProfileDetailResponse = {}  # type: ignore[typeddict-item]
    if data.get("profile") is not None:
        import capo_rolesanywhere.types.profile_detail

        out["profile"] = capo_rolesanywhere.types.profile_detail._deserialize_json(
            data["profile"]
        )
    return out
