"""Generated from Smithy shape ``com.amazonaws.route53profiles#CreateProfileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53profiles.types.profile


class CreateProfileResponse(TypedDict, closed=True):
    profile: NotRequired["capo_route53profiles.types.profile.Profile"]
    """<p> The Profile that you just created. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateProfileResponse:
    out: CreateProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("Profile") is not None:
        import capo_route53profiles.types.profile

        out["profile"] = capo_route53profiles.types.profile._deserialize_json(
            data["Profile"]
        )
    return out
