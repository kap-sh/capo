"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#SaasDeploymentTemplateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.saas_deployment_template

SaasDeploymentTemplateList: TypeAlias = list[
    "capo_marketplace_discovery.types.saas_deployment_template.SaasDeploymentTemplate"
]


# --- restJson1 ser/de ---
def serialize_json(value: SaasDeploymentTemplateList) -> list:
    import capo_marketplace_discovery.types.saas_deployment_template

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_discovery.types.saas_deployment_template.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> SaasDeploymentTemplateList:
    import capo_marketplace_discovery.types.saas_deployment_template

    out: SaasDeploymentTemplateList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.saas_deployment_template.deserialize_json(
                item
            )
        )
    return out
