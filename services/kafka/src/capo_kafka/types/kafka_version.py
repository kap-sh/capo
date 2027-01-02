"""Generated from Smithy shape ``com.amazonaws.kafka#KafkaVersion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string
    import capo_kafka.types.kafka_version_status


class KafkaVersion(TypedDict, closed=True):
    version: NotRequired["capo_kafka.types.__string.__string"]
    status: NotRequired["capo_kafka.types.kafka_version_status.KafkaVersionStatus"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> KafkaVersion:
    out: KafkaVersion = {}  # type: ignore[typeddict-item]
    if data.get("version") is not None:
        out["version"] = data["version"]
    if data.get("status") is not None:
        import capo_kafka.types.kafka_version_status

        out["status"] = capo_kafka.types.kafka_version_status._deserialize_json(
            data["status"]
        )
    return out
