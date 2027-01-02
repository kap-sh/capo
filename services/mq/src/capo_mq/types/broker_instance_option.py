"""Generated from Smithy shape ``com.amazonaws.mq#BrokerInstanceOption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__list_of__string
    import capo_mq.types.__list_of_availability_zone
    import capo_mq.types.__list_of_deployment_mode
    import capo_mq.types.__string
    import capo_mq.types.broker_storage_type
    import capo_mq.types.engine_type


class BrokerInstanceOption(TypedDict, closed=True):
    availability_zones: NotRequired[
        "capo_mq.types.__list_of_availability_zone.__listOfAvailabilityZone"
    ]
    """<p>The list of available az.</p>"""
    engine_type: NotRequired["capo_mq.types.engine_type.EngineType"]
    """<p>The broker's engine type.</p>"""
    host_instance_type: NotRequired["capo_mq.types.__string.__string"]
    """<p>The broker's instance type.</p>"""
    storage_type: NotRequired["capo_mq.types.broker_storage_type.BrokerStorageType"]
    """<p>The broker's storage type.</p>"""
    supported_deployment_modes: NotRequired[
        "capo_mq.types.__list_of_deployment_mode.__listOfDeploymentMode"
    ]
    """<p>The list of supported deployment modes.</p>"""
    supported_engine_versions: NotRequired[
        "capo_mq.types.__list_of__string.__listOf__string"
    ]
    """<p>The list of supported engine versions.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BrokerInstanceOption:
    out: BrokerInstanceOption = {}  # type: ignore[typeddict-item]
    if data.get("availabilityZones") is not None:
        import capo_mq.types.__list_of_availability_zone

        out["availability_zones"] = (
            capo_mq.types.__list_of_availability_zone._deserialize_json(
                data["availabilityZones"]
            )
        )
    if data.get("engineType") is not None:
        import capo_mq.types.engine_type

        out["engine_type"] = capo_mq.types.engine_type._deserialize_json(
            data["engineType"]
        )
    if data.get("hostInstanceType") is not None:
        out["host_instance_type"] = data["hostInstanceType"]
    if data.get("storageType") is not None:
        import capo_mq.types.broker_storage_type

        out["storage_type"] = capo_mq.types.broker_storage_type._deserialize_json(
            data["storageType"]
        )
    if data.get("supportedDeploymentModes") is not None:
        import capo_mq.types.__list_of_deployment_mode

        out["supported_deployment_modes"] = (
            capo_mq.types.__list_of_deployment_mode._deserialize_json(
                data["supportedDeploymentModes"]
            )
        )
    if data.get("supportedEngineVersions") is not None:
        import capo_mq.types.__list_of__string

        out["supported_engine_versions"] = (
            capo_mq.types.__list_of__string._deserialize_json(
                data["supportedEngineVersions"]
            )
        )
    return out
