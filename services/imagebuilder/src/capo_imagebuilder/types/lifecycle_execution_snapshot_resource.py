"""Generated from Smithy shape ``com.amazonaws.imagebuilder#LifecycleExecutionSnapshotResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.lifecycle_execution_resource_state
    import capo_imagebuilder.types.non_empty_string


class LifecycleExecutionSnapshotResource(TypedDict, closed=True):
    snapshot_id: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>Identifies the impacted snapshot resource.</p>"""
    state: NotRequired[
        "capo_imagebuilder.types.lifecycle_execution_resource_state.LifecycleExecutionResourceState"
    ]
    """<p>The runtime status of the lifecycle action taken for the snapshot.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LifecycleExecutionSnapshotResource:
    out: LifecycleExecutionSnapshotResource = {}  # type: ignore[typeddict-item]
    if data.get("snapshotId") is not None:
        out["snapshot_id"] = data["snapshotId"]
    if data.get("state") is not None:
        import capo_imagebuilder.types.lifecycle_execution_resource_state

        out["state"] = (
            capo_imagebuilder.types.lifecycle_execution_resource_state._deserialize_json(
                data["state"]
            )
        )
    return out
