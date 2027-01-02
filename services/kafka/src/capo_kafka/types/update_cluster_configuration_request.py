"""Generated from Smithy shape ``com.amazonaws.kafka#UpdateClusterConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string
    import capo_kafka.types.configuration_info


class UpdateClusterConfigurationRequest(TypedDict, closed=True):
    cluster_arn: "capo_kafka.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) that uniquely identifies the cluster.</p>"""
    configuration_info: NotRequired[
        "capo_kafka.types.configuration_info.ConfigurationInfo"
    ]
    """<p>Represents the configuration that you want MSK to use for the brokers in a cluster.</p>"""
    current_version: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The version of the cluster that needs to be updated.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateClusterConfigurationRequest) -> dict:
    out: dict = {}
    if "configuration_info" in value:
        import capo_kafka.types.configuration_info

        out["configurationInfo"] = capo_kafka.types.configuration_info._serialize_json(
            value["configuration_info"]
        )
    if "current_version" in value:
        out["currentVersion"] = value["current_version"]
    return out
