"""Generated from Smithy shape ``com.amazonaws.kafka#UpdateBrokerStorageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__list_of_broker_ebs_volume_info
    import capo_kafka.types.__string


class UpdateBrokerStorageRequest(TypedDict, closed=True):
    cluster_arn: "capo_kafka.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) that uniquely identifies the cluster.</p>"""
    current_version: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The version of cluster to update from. A successful operation will then generate a new version.</p>"""
    target_broker_ebs_volume_info: NotRequired[
        "capo_kafka.types.__list_of_broker_ebs_volume_info.__listOfBrokerEBSVolumeInfo"
    ]
    """<p>Describes the target volume size and the ID of the broker to apply the update to.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateBrokerStorageRequest) -> dict:
    out: dict = {}
    if "current_version" in value:
        out["currentVersion"] = value["current_version"]
    if "target_broker_ebs_volume_info" in value:
        import capo_kafka.types.__list_of_broker_ebs_volume_info

        out["targetBrokerEBSVolumeInfo"] = (
            capo_kafka.types.__list_of_broker_ebs_volume_info._serialize_json(
                value["target_broker_ebs_volume_info"]
            )
        )
    return out
