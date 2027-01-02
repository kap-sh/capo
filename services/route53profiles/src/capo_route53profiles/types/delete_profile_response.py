"""Generated from Smithy shape ``com.amazonaws.route53profiles#DeleteProfileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53profiles.types.profile


class DeleteProfileResponse(TypedDict, closed=True):
    profile: NotRequired["capo_route53profiles.types.profile.Profile"]
    """<p> Information about the <code>DeleteProfile</code> request, including the status of the request. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteProfileResponse:
    out: DeleteProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("Profile") is not None:
        import capo_route53profiles.types.profile

        out["profile"] = capo_route53profiles.types.profile._deserialize_json(
            data["Profile"]
        )
    return out
