"""Generated from Smithy shape ``com.amazonaws.mgn#DataReplicationError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.data_replication_error_string
    import capo_mgn.types.large_bounded_string


class DataReplicationError(TypedDict, closed=True):
    error: NotRequired[
        "capo_mgn.types.data_replication_error_string.DataReplicationErrorString"
    ]
    """<p>Error in data replication.</p>"""
    raw_error: NotRequired["capo_mgn.types.large_bounded_string.LargeBoundedString"]
    """<p>Error in data replication.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataReplicationError:
    out: DataReplicationError = {}  # type: ignore[typeddict-item]
    if data.get("error") is not None:
        out["error"] = data["error"]
    if data.get("rawError") is not None:
        out["raw_error"] = data["rawError"]
    return out
