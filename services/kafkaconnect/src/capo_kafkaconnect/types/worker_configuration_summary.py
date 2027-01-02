"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#WorkerConfigurationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__string
    import capo_kafkaconnect.types.__timestamp_iso8601
    import capo_kafkaconnect.types.worker_configuration_revision_summary
    import capo_kafkaconnect.types.worker_configuration_state


class WorkerConfigurationSummary(TypedDict, closed=True):
    creation_time: NotRequired[
        "capo_kafkaconnect.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The time that a worker configuration was created.</p>"""
    description: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>The description of a worker configuration.</p>"""
    latest_revision: NotRequired[
        "capo_kafkaconnect.types.worker_configuration_revision_summary.WorkerConfigurationRevisionSummary"
    ]
    """<p>The latest revision of a worker configuration.</p>"""
    name: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>The name of the worker configuration.</p>"""
    worker_configuration_arn: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the worker configuration.</p>"""
    worker_configuration_state: NotRequired[
        "capo_kafkaconnect.types.worker_configuration_state.WorkerConfigurationState"
    ]
    """<p>The state of the worker configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WorkerConfigurationSummary:
    out: WorkerConfigurationSummary = {}  # type: ignore[typeddict-item]
    if data.get("creationTime") is not None:
        import capo_kafkaconnect.types.__timestamp_iso8601

        out["creation_time"] = (
            capo_kafkaconnect.types.__timestamp_iso8601._deserialize_json(
                data["creationTime"]
            )
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("latestRevision") is not None:
        import capo_kafkaconnect.types.worker_configuration_revision_summary

        out["latest_revision"] = (
            capo_kafkaconnect.types.worker_configuration_revision_summary._deserialize_json(
                data["latestRevision"]
            )
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("workerConfigurationArn") is not None:
        out["worker_configuration_arn"] = data["workerConfigurationArn"]
    if data.get("workerConfigurationState") is not None:
        out["worker_configuration_state"] = data["workerConfigurationState"]
    return out
