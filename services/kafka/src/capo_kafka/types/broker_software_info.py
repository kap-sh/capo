"""Generated from Smithy shape ``com.amazonaws.kafka#BrokerSoftwareInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__long
    import capo_kafka.types.__string


class BrokerSoftwareInfo(TypedDict, closed=True):
    configuration_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the configuration used for the cluster. This field isn't visible in this preview release.</p>"""
    configuration_revision: NotRequired["capo_kafka.types.__long.__long"]
    """<p>The revision of the configuration to use. This field isn't visible in this preview release.</p>"""
    kafka_version: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The version of Apache Kafka.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BrokerSoftwareInfo:
    out: BrokerSoftwareInfo = {}  # type: ignore[typeddict-item]
    if data.get("configurationArn") is not None:
        out["configuration_arn"] = data["configurationArn"]
    if data.get("configurationRevision") is not None:
        out["configuration_revision"] = data["configurationRevision"]
    if data.get("kafkaVersion") is not None:
        out["kafka_version"] = data["kafkaVersion"]
    return out
