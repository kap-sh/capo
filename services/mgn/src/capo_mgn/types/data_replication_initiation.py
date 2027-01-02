"""Generated from Smithy shape ``com.amazonaws.mgn#DataReplicationInitiation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.data_replication_initiation_steps
    import capo_mgn.types.iso8601_datetime_string


class DataReplicationInitiation(TypedDict, closed=True):
    start_date_time: NotRequired[
        "capo_mgn.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>Request to query data initiation start date and time.</p>"""
    next_attempt_date_time: NotRequired[
        "capo_mgn.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>Request to query next data initiation date and time.</p>"""
    steps: NotRequired[
        "capo_mgn.types.data_replication_initiation_steps.DataReplicationInitiationSteps"
    ]
    """<p>Request to query data initiation steps.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataReplicationInitiation:
    out: DataReplicationInitiation = {}  # type: ignore[typeddict-item]
    if data.get("startDateTime") is not None:
        out["start_date_time"] = data["startDateTime"]
    if data.get("nextAttemptDateTime") is not None:
        out["next_attempt_date_time"] = data["nextAttemptDateTime"]
    if data.get("steps") is not None:
        import capo_mgn.types.data_replication_initiation_steps

        out["steps"] = (
            capo_mgn.types.data_replication_initiation_steps._deserialize_json(
                data["steps"]
            )
        )
    return out
