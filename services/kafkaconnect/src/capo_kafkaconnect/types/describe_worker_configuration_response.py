"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#DescribeWorkerConfigurationResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__string
    import capo_kafkaconnect.types.__timestamp_iso8601
    import capo_kafkaconnect.types.worker_configuration_revision_description
    import capo_kafkaconnect.types.worker_configuration_state


class DescribeWorkerConfigurationResponse(TypedDict, closed=True):
    creation_time: NotRequired[
        "capo_kafkaconnect.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The time that the worker configuration was created.</p>"""
    description: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>The description of the worker configuration.</p>"""
    latest_revision: NotRequired[
        "capo_kafkaconnect.types.worker_configuration_revision_description.WorkerConfigurationRevisionDescription"
    ]
    """<p>The latest revision of the custom configuration.</p>"""
    name: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>The name of the worker configuration.</p>"""
    worker_configuration_arn: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the custom configuration.</p>"""
    worker_configuration_state: NotRequired[
        "capo_kafkaconnect.types.worker_configuration_state.WorkerConfigurationState"
    ]
    """<p>The state of the worker configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeWorkerConfigurationResponse:
    out: DescribeWorkerConfigurationResponse = {}  # type: ignore[typeddict-item]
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
        import capo_kafkaconnect.types.worker_configuration_revision_description

        out["latest_revision"] = (
            capo_kafkaconnect.types.worker_configuration_revision_description._deserialize_json(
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


def _redact_sensitive(value: DescribeWorkerConfigurationResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "latest_revision" in value:
        import capo_kafkaconnect.types.worker_configuration_revision_description

        out["latest_revision"] = (
            capo_kafkaconnect.types.worker_configuration_revision_description._redact_sensitive(
                value["latest_revision"]
            )
        )
    return out
