"""Generated from Smithy shape ``com.amazonaws.mediatailor#GetPrefetchScheduleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__string


class GetPrefetchScheduleRequest(TypedDict, closed=True):
    name: "capo_mediatailor.types.__string.__string"
    """<p>The name of the prefetch schedule. The name must be unique among all prefetch schedules that are associated with the specified playback configuration.</p>"""
    playback_configuration_name: "capo_mediatailor.types.__string.__string"
    """<p>Returns information about the prefetch schedule for a specific playback configuration. If you call <code>GetPrefetchSchedule</code> on an expired prefetch schedule, MediaTailor returns an HTTP 404 status code.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetPrefetchScheduleRequest) -> dict:
    out: dict = {}
    return out
