"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEcsTaskDefinitionProxyConfigurationDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_ecs_task_definition_proxy_configuration_proxy_configuration_properties_list
    import capo_securityhub.types.non_empty_string


class AwsEcsTaskDefinitionProxyConfigurationDetails(TypedDict, closed=True):
    container_name: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The name of the container that will serve as the App Mesh proxy.</p>"""
    proxy_configuration_properties: NotRequired[
        "capo_securityhub.types.aws_ecs_task_definition_proxy_configuration_proxy_configuration_properties_list.AwsEcsTaskDefinitionProxyConfigurationProxyConfigurationPropertiesList"
    ]
    """<p>The set of network configuration parameters to provide to the Container Network Interface (CNI) plugin, specified as key-value pairs.</p>"""
    type: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The proxy type.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEcsTaskDefinitionProxyConfigurationDetails) -> dict:
    out: dict = {}
    if "container_name" in value:
        out["ContainerName"] = value["container_name"]
    if "proxy_configuration_properties" in value:
        import capo_securityhub.types.aws_ecs_task_definition_proxy_configuration_proxy_configuration_properties_list

        out["ProxyConfigurationProperties"] = (
            capo_securityhub.types.aws_ecs_task_definition_proxy_configuration_proxy_configuration_properties_list._serialize_json(
                value["proxy_configuration_properties"]
            )
        )
    if "type" in value:
        out["Type"] = value["type"]
    return out


def _deserialize_json(data: dict) -> AwsEcsTaskDefinitionProxyConfigurationDetails:
    out: AwsEcsTaskDefinitionProxyConfigurationDetails = {}  # type: ignore[typeddict-item]
    if data.get("ContainerName") is not None:
        out["container_name"] = data["ContainerName"]
    if data.get("ProxyConfigurationProperties") is not None:
        import capo_securityhub.types.aws_ecs_task_definition_proxy_configuration_proxy_configuration_properties_list

        out["proxy_configuration_properties"] = (
            capo_securityhub.types.aws_ecs_task_definition_proxy_configuration_proxy_configuration_properties_list._deserialize_json(
                data["ProxyConfigurationProperties"]
            )
        )
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    return out
