"""Generated from Smithy shape ``com.amazonaws.kafka#CompatibleKafkaVersion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__list_of__string
    import capo_kafka.types.__string


class CompatibleKafkaVersion(TypedDict, closed=True):
    source_version: NotRequired["capo_kafka.types.__string.__string"]
    """<p>An Apache Kafka version.</p>"""
    target_versions: NotRequired["capo_kafka.types.__list_of__string.__listOf__string"]
    """<p>A list of Apache Kafka versions.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CompatibleKafkaVersion:
    out: CompatibleKafkaVersion = {}  # type: ignore[typeddict-item]
    if data.get("sourceVersion") is not None:
        out["source_version"] = data["sourceVersion"]
    if data.get("targetVersions") is not None:
        import capo_kafka.types.__list_of__string

        out["target_versions"] = capo_kafka.types.__list_of__string._deserialize_json(
            data["targetVersions"]
        )
    return out
