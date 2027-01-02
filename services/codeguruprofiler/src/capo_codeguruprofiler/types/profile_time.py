"""Generated from Smithy shape ``com.amazonaws.codeguruprofiler#ProfileTime``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeguruprofiler.types.timestamp


class ProfileTime(TypedDict, closed=True):
    start: NotRequired["capo_codeguruprofiler.types.timestamp.Timestamp"]
    """<p>The start time of a profile. It is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProfileTime:
    out: ProfileTime = {}  # type: ignore[typeddict-item]
    if data.get("start") is not None:
        import capo_codeguruprofiler.types.timestamp

        out["start"] = capo_codeguruprofiler.types.timestamp._deserialize_json(
            data["start"]
        )
    return out
