"""Generated from Smithy shape ``com.amazonaws.drs#DataReplicationInitiation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.data_replication_initiation_steps
    import capo_drs.types.iso8601_datetime_string


class DataReplicationInitiation(TypedDict, closed=True):
    start_date_time: NotRequired[
        "capo_drs.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>The date and time of the current attempt to initiate data replication.</p>"""
    next_attempt_date_time: NotRequired[
        "capo_drs.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>The date and time of the next attempt to initiate data replication.</p>"""
    steps: NotRequired[
        "capo_drs.types.data_replication_initiation_steps.DataReplicationInitiationSteps"
    ]
    """<p>The steps of the current attempt to initiate data replication.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataReplicationInitiation:
    out: DataReplicationInitiation = {}  # type: ignore[typeddict-item]
    if data.get("startDateTime") is not None:
        out["start_date_time"] = data["startDateTime"]
    if data.get("nextAttemptDateTime") is not None:
        out["next_attempt_date_time"] = data["nextAttemptDateTime"]
    if data.get("steps") is not None:
        import capo_drs.types.data_replication_initiation_steps

        out["steps"] = (
            capo_drs.types.data_replication_initiation_steps._deserialize_json(
                data["steps"]
            )
        )
    return out
