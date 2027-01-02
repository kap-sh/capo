"""Generated from Smithy shape ``com.amazonaws.kafka#DeleteConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string
    import capo_kafka.types.configuration_state


class DeleteConfigurationResponse(TypedDict, closed=True):
    arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) that uniquely identifies an MSK configuration.</p>"""
    state: NotRequired["capo_kafka.types.configuration_state.ConfigurationState"]
    """<p>The state of the configuration. The possible states are ACTIVE, DELETING, and DELETE_FAILED. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteConfigurationResponse:
    out: DeleteConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("state") is not None:
        import capo_kafka.types.configuration_state

        out["state"] = capo_kafka.types.configuration_state._deserialize_json(
            data["state"]
        )
    return out
