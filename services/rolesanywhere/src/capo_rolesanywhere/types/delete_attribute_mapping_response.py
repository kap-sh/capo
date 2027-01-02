"""Generated from Smithy shape ``com.amazonaws.rolesanywhere#DeleteAttributeMappingResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_rolesanywhere.errors import DeserializationError

if TYPE_CHECKING:
    import capo_rolesanywhere.types.profile_detail


class DeleteAttributeMappingResponse(TypedDict, closed=True):
    profile: "capo_rolesanywhere.types.profile_detail.ProfileDetail"
    """<p>The state of the profile after a read or write operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteAttributeMappingResponse:
    out: DeleteAttributeMappingResponse = {}  # type: ignore[typeddict-item]
    if data.get("profile") is not None:
        import capo_rolesanywhere.types.profile_detail

        out["profile"] = capo_rolesanywhere.types.profile_detail._deserialize_json(
            data["profile"]
        )
    else:
        raise DeserializationError("DeleteAttributeMappingResponse.profile required")
    return out
