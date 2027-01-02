"""Generated from Smithy shape ``com.amazonaws.drs#RecoveryInstanceDataReplicationError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.failback_replication_error
    import capo_drs.types.large_bounded_string


class RecoveryInstanceDataReplicationError(TypedDict, closed=True):
    error: NotRequired[
        "capo_drs.types.failback_replication_error.FailbackReplicationError"
    ]
    """<p>Error in data replication.</p>"""
    raw_error: NotRequired["capo_drs.types.large_bounded_string.LargeBoundedString"]
    """<p>Error in data replication.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RecoveryInstanceDataReplicationError:
    out: RecoveryInstanceDataReplicationError = {}  # type: ignore[typeddict-item]
    if data.get("error") is not None:
        out["error"] = data["error"]
    if data.get("rawError") is not None:
        out["raw_error"] = data["rawError"]
    return out
