"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#SaasDeploymentTemplate``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_marketplace_discovery.errors import DeserializationError, SerializationError
from capo_marketplace_discovery.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.saas_cloud_formation_deployment_template


class SaasDeploymentTemplateCloudFormationDeploymentTemplateMember(
    TypedDict, closed=True
):
    cloudFormationDeploymentTemplate: "capo_marketplace_discovery.types.saas_cloud_formation_deployment_template.SaasCloudFormationDeploymentTemplate"


SaasDeploymentTemplate: TypeAlias = (
    SaasDeploymentTemplateCloudFormationDeploymentTemplateMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: SaasDeploymentTemplate) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SaasDeploymentTemplate: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "cloudFormationDeploymentTemplate" in value:
        import capo_marketplace_discovery.types.saas_cloud_formation_deployment_template

        return {
            "cloudFormationDeploymentTemplate": capo_marketplace_discovery.types.saas_cloud_formation_deployment_template.serialize_json(
                value["cloudFormationDeploymentTemplate"]
            )
        }
    else:
        raise SerializationError("SaasDeploymentTemplate: no variant present")


def deserialize_json(data: dict) -> SaasDeploymentTemplate:
    if data.get("cloudFormationDeploymentTemplate") is not None:
        import capo_marketplace_discovery.types.saas_cloud_formation_deployment_template

        return {
            "cloudFormationDeploymentTemplate": capo_marketplace_discovery.types.saas_cloud_formation_deployment_template.deserialize_json(
                data["cloudFormationDeploymentTemplate"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("SaasDeploymentTemplate: no recognized variant key")
