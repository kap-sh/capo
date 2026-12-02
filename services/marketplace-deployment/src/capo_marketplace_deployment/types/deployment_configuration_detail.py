"""Generated from Smithy shape ``com.amazonaws.marketplacedeployment#DeploymentConfigurationDetail``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_marketplace_deployment.errors import DeserializationError, SerializationError
from capo_marketplace_deployment.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_marketplace_deployment.types.data_as_a_service_configuration_detail


class DeploymentConfigurationDetailDataAsAServiceMember(TypedDict, closed=True):
    dataAsAService: "capo_marketplace_deployment.types.data_as_a_service_configuration_detail.DataAsAServiceConfigurationDetail"


DeploymentConfigurationDetail: TypeAlias = (
    DeploymentConfigurationDetailDataAsAServiceMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: DeploymentConfigurationDetail) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"DeploymentConfigurationDetail: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "dataAsAService" in value:
        import capo_marketplace_deployment.types.data_as_a_service_configuration_detail

        return {
            "dataAsAService": capo_marketplace_deployment.types.data_as_a_service_configuration_detail.serialize_json(
                value["dataAsAService"]
            )
        }
    else:
        raise SerializationError("DeploymentConfigurationDetail: no variant present")


def deserialize_json(data: dict) -> DeploymentConfigurationDetail:
    if data.get("dataAsAService") is not None:
        import capo_marketplace_deployment.types.data_as_a_service_configuration_detail

        return {
            "dataAsAService": capo_marketplace_deployment.types.data_as_a_service_configuration_detail.deserialize_json(
                data["dataAsAService"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "DeploymentConfigurationDetail: no recognized variant key"
        )
