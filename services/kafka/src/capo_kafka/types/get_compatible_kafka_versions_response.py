"""Generated from Smithy shape ``com.amazonaws.kafka#GetCompatibleKafkaVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__list_of_compatible_kafka_version


class GetCompatibleKafkaVersionsResponse(TypedDict, closed=True):
    compatible_kafka_versions: NotRequired[
        "capo_kafka.types.__list_of_compatible_kafka_version.__listOfCompatibleKafkaVersion"
    ]
    """<p>A list of CompatibleKafkaVersion objects.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCompatibleKafkaVersionsResponse:
    out: GetCompatibleKafkaVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("compatibleKafkaVersions") is not None:
        import capo_kafka.types.__list_of_compatible_kafka_version

        out["compatible_kafka_versions"] = (
            capo_kafka.types.__list_of_compatible_kafka_version._deserialize_json(
                data["compatibleKafkaVersions"]
            )
        )
    return out
