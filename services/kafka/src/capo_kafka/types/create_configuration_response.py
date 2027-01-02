"""Generated from Smithy shape ``com.amazonaws.kafka#CreateConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string
    import capo_kafka.types.__timestamp_iso8601
    import capo_kafka.types.configuration_revision
    import capo_kafka.types.configuration_state


class CreateConfigurationResponse(TypedDict, closed=True):
    arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the configuration.</p>"""
    creation_time: NotRequired[
        "capo_kafka.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The time when the configuration was created.</p>"""
    latest_revision: NotRequired[
        "capo_kafka.types.configuration_revision.ConfigurationRevision"
    ]
    """<p>Latest revision of the configuration.</p>"""
    name: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The name of the configuration.</p>"""
    state: NotRequired["capo_kafka.types.configuration_state.ConfigurationState"]
    """<p>The state of the configuration. The possible states are ACTIVE, DELETING, and DELETE_FAILED. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateConfigurationResponse:
    out: CreateConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("creationTime") is not None:
        import capo_kafka.types.__timestamp_iso8601

        out["creation_time"] = capo_kafka.types.__timestamp_iso8601._deserialize_json(
            data["creationTime"]
        )
    if data.get("latestRevision") is not None:
        import capo_kafka.types.configuration_revision

        out["latest_revision"] = (
            capo_kafka.types.configuration_revision._deserialize_json(
                data["latestRevision"]
            )
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("state") is not None:
        import capo_kafka.types.configuration_state

        out["state"] = capo_kafka.types.configuration_state._deserialize_json(
            data["state"]
        )
    return out
