"""Generated from Smithy shape ``com.amazonaws.mgn#DataReplicationInitiationStep``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.data_replication_initiation_step_name
    import capo_mgn.types.data_replication_initiation_step_status


class DataReplicationInitiationStep(TypedDict, closed=True):
    name: NotRequired[
        "capo_mgn.types.data_replication_initiation_step_name.DataReplicationInitiationStepName"
    ]
    """<p>Request to query data initiation step name.</p>"""
    status: NotRequired[
        "capo_mgn.types.data_replication_initiation_step_status.DataReplicationInitiationStepStatus"
    ]
    """<p>Request to query data initiation status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataReplicationInitiationStep:
    out: DataReplicationInitiationStep = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    return out
