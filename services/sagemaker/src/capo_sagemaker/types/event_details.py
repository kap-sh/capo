"""Generated from Smithy shape ``com.amazonaws.sagemaker#EventDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.event_metadata


class EventDetails(TypedDict, closed=True):
    event_metadata: NotRequired["capo_sagemaker.types.event_metadata.EventMetadata"]
    """<p>Metadata specific to the event, which may include information about the cluster, instance group, or instance involved.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EventDetails:
    out: EventDetails = {}  # type: ignore[typeddict-item]
    if data.get("EventMetadata") is not None:
        import capo_sagemaker.types.event_metadata

        out["event_metadata"] = (
            capo_sagemaker.types.event_metadata._deserialize_aws_json_1_1(
                data["EventMetadata"]
            )
        )
    return out
