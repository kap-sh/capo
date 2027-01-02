"""Generated from Smithy shape ``com.amazonaws.ivs#CreatePlaybackRestrictionPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs.types.playback_restriction_policy


class CreatePlaybackRestrictionPolicyResponse(TypedDict, closed=True):
    playback_restriction_policy: NotRequired[
        "capo_ivs.types.playback_restriction_policy.PlaybackRestrictionPolicy"
    ]
    """<p/>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreatePlaybackRestrictionPolicyResponse:
    out: CreatePlaybackRestrictionPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("playbackRestrictionPolicy") is not None:
        import capo_ivs.types.playback_restriction_policy

        out["playback_restriction_policy"] = (
            capo_ivs.types.playback_restriction_policy._deserialize_json(
                data["playbackRestrictionPolicy"]
            )
        )
    return out
