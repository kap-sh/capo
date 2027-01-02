"""Generated from Smithy shape ``com.amazonaws.ivs#PlaybackRestrictionPolicyAllowedOriginList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs.types.playback_restriction_policy_allowed_origin

PlaybackRestrictionPolicyAllowedOriginList: TypeAlias = list[
    "capo_ivs.types.playback_restriction_policy_allowed_origin.PlaybackRestrictionPolicyAllowedOrigin"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PlaybackRestrictionPolicyAllowedOriginList) -> list:
    return list(value)


def _deserialize_json(data: list) -> PlaybackRestrictionPolicyAllowedOriginList:
    return [item for item in data if item is not None]
