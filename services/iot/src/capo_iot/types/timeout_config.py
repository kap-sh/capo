"""Generated from Smithy shape ``com.amazonaws.iot#TimeoutConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.in_progress_timeout_in_minutes


class TimeoutConfig(TypedDict, closed=True):
    in_progress_timeout_in_minutes: NotRequired[
        "capo_iot.types.in_progress_timeout_in_minutes.InProgressTimeoutInMinutes"
    ]
    """<p>Specifies the amount of time, in minutes, this device has to finish execution of this job. The timeout interval can be anywhere between 1 minute and 7 days (1 to 10080 minutes). The in progress timer can't be updated and will apply to all job executions for the job. Whenever a job execution remains in the IN_PROGRESS status for longer than this interval, the job execution will fail and switch to the terminal <code>TIMED_OUT</code> status.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TimeoutConfig) -> dict:
    out: dict = {}
    if "in_progress_timeout_in_minutes" in value:
        out["inProgressTimeoutInMinutes"] = value["in_progress_timeout_in_minutes"]
    return out


def _deserialize_json(data: dict) -> TimeoutConfig:
    out: TimeoutConfig = {}  # type: ignore[typeddict-item]
    if data.get("inProgressTimeoutInMinutes") is not None:
        out["in_progress_timeout_in_minutes"] = data["inProgressTimeoutInMinutes"]
    return out
