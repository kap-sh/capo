"""Generated from Smithy shape ``com.amazonaws.emrserverless#InitialCapacityConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_serverless.types.worker_counts
    import capo_emr_serverless.types.worker_resource_config


class InitialCapacityConfig(TypedDict, closed=True):
    worker_count: "capo_emr_serverless.types.worker_counts.WorkerCounts"
    """<p>The number of workers in the initial capacity configuration.</p>"""
    worker_configuration: NotRequired[
        "capo_emr_serverless.types.worker_resource_config.WorkerResourceConfig"
    ]
    """<p>The resource configuration of the initial capacity configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: InitialCapacityConfig) -> dict:
    out: dict = {}
    out["workerCount"] = value.get("worker_count", 0)
    if "worker_configuration" in value:
        import capo_emr_serverless.types.worker_resource_config

        out["workerConfiguration"] = (
            capo_emr_serverless.types.worker_resource_config._serialize_json(
                value["worker_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> InitialCapacityConfig:
    out: InitialCapacityConfig = {}  # type: ignore[typeddict-item]
    if data.get("workerCount") is not None:
        out["worker_count"] = data["workerCount"]
    else:
        out["worker_count"] = 0
    if data.get("workerConfiguration") is not None:
        import capo_emr_serverless.types.worker_resource_config

        out["worker_configuration"] = (
            capo_emr_serverless.types.worker_resource_config._deserialize_json(
                data["workerConfiguration"]
            )
        )
    return out
