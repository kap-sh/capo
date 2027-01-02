"""Generated from Smithy shape ``com.amazonaws.codeguruprofiler#ProfileTimes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguruprofiler.types.profile_time

ProfileTimes: TypeAlias = list["capo_codeguruprofiler.types.profile_time.ProfileTime"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProfileTimes:
    import capo_codeguruprofiler.types.profile_time

    out: ProfileTimes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codeguruprofiler.types.profile_time._deserialize_json(item))
    return out
