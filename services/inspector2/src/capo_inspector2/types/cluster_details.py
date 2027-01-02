"""Generated from Smithy shape ``com.amazonaws.inspector2#ClusterDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_inspector2.types.cluster_metadata


class ClusterDetails(TypedDict, closed=True):
    last_in_use: "datetime.datetime"
    """<p>The last timestamp when Amazon Inspector recorded the image in use in the task or pod in the cluster.</p>"""
    running_unit_count: NotRequired["int"]
    """<p>The number of tasks or pods where an image was running on the cluster.</p>"""
    stopped_unit_count: NotRequired["int"]
    """<p>The number of tasks or pods where an image was stopped on the cluster in the last 24 hours.</p>"""
    cluster_metadata: "capo_inspector2.types.cluster_metadata.ClusterMetadata"


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ClusterDetails:
    out: ClusterDetails = {}  # type: ignore[typeddict-item]
    if data.get("lastInUse") is not None:
        import capo_inspector2.types._prelude.timestamp

        out["last_in_use"] = capo_inspector2.types._prelude.timestamp._deserialize_json(
            data["lastInUse"]
        )
    else:
        import datetime

        out["last_in_use"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("runningUnitCount") is not None:
        out["running_unit_count"] = data["runningUnitCount"]
    if data.get("stoppedUnitCount") is not None:
        out["stopped_unit_count"] = data["stoppedUnitCount"]
    if data.get("clusterMetadata") is not None:
        import capo_inspector2.types.cluster_metadata

        out["cluster_metadata"] = (
            capo_inspector2.types.cluster_metadata._deserialize_json(
                data["clusterMetadata"]
            )
        )
    else:
        out["cluster_metadata"] = {"$unknown": {"name": ""}}
    return out
