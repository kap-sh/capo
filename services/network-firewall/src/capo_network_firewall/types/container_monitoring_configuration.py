"""Generated from Smithy shape ``com.amazonaws.networkfirewall#ContainerMonitoringConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_firewall.types.container_attribute_filter_groups
    import capo_network_firewall.types.container_attributes
    import capo_network_firewall.types.resource_arn


class ContainerMonitoringConfiguration(TypedDict, closed=True):
    cluster_arn: "capo_network_firewall.types.resource_arn.ResourceArn"
    """<p>The ARN of the Amazon ECS or Amazon EKS cluster to monitor. The cluster must be in the same Region and account as the container association.</p>"""
    attribute_filters: NotRequired[
        "capo_network_firewall.types.container_attributes.ContainerAttributes"
    ]
    """<p>Specifies key-value pairs that filter which containers Network Firewall tracks. Network Firewall tracks a container only if it matches every filter in the list. You can specify either <code>AttributeFilters</code> or <code>AttributeFilterGroups</code>, but not both. For Amazon EKS, you can filter by namespace and Kubernetes labels. For Amazon ECS, you can filter by container instance attributes (EC2 launch type only).</p> <p>Attribute values can contain wildcard patterns, for example <code>payments-*</code>. Attribute keys must match exactly.</p>"""
    attribute_filter_groups: NotRequired[
        "capo_network_firewall.types.container_attribute_filter_groups.ContainerAttributeFilterGroups"
    ]
    """<p>Specifies groups of key-value filters that select which containers Network Firewall tracks. Network Firewall tracks a container if it matches every filter in at least one group. You can specify up to 10 groups. You can specify either <code>AttributeFilters</code> or <code>AttributeFilterGroups</code>, but not both. For Amazon EKS, you can filter by namespace and Kubernetes labels. For Amazon ECS, you can filter by container instance attributes (EC2 launch type only).</p> <p>Attribute values can contain wildcard patterns, for example <code>payments-*</code>. Attribute keys must match exactly.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ContainerMonitoringConfiguration) -> dict:
    out: dict = {}
    out["ClusterArn"] = value["cluster_arn"]
    if "attribute_filters" in value:
        import capo_network_firewall.types.container_attributes

        out["AttributeFilters"] = (
            capo_network_firewall.types.container_attributes._serialize_aws_json_1_0(
                value["attribute_filters"]
            )
        )
    if "attribute_filter_groups" in value:
        import capo_network_firewall.types.container_attribute_filter_groups

        out["AttributeFilterGroups"] = (
            capo_network_firewall.types.container_attribute_filter_groups._serialize_aws_json_1_0(
                value["attribute_filter_groups"]
            )
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> ContainerMonitoringConfiguration:
    out: ContainerMonitoringConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ClusterArn") is not None:
        out["cluster_arn"] = data["ClusterArn"]
    else:
        out["cluster_arn"] = ""
    if data.get("AttributeFilters") is not None:
        import capo_network_firewall.types.container_attributes

        out["attribute_filters"] = (
            capo_network_firewall.types.container_attributes._deserialize_aws_json_1_0(
                data["AttributeFilters"]
            )
        )
    if data.get("AttributeFilterGroups") is not None:
        import capo_network_firewall.types.container_attribute_filter_groups

        out["attribute_filter_groups"] = (
            capo_network_firewall.types.container_attribute_filter_groups._deserialize_aws_json_1_0(
                data["AttributeFilterGroups"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ContainerMonitoringConfiguration) -> dict:
    out: dict = {}
    out["ClusterArn"] = value["cluster_arn"]
    if "attribute_filters" in value:
        import capo_network_firewall.types.container_attributes

        out["AttributeFilters"] = (
            capo_network_firewall.types.container_attributes._serialize_cbor(
                value["attribute_filters"]
            )
        )
    if "attribute_filter_groups" in value:
        import capo_network_firewall.types.container_attribute_filter_groups

        out["AttributeFilterGroups"] = (
            capo_network_firewall.types.container_attribute_filter_groups._serialize_cbor(
                value["attribute_filter_groups"]
            )
        )
    return out


def _deserialize_cbor(data: dict) -> ContainerMonitoringConfiguration:
    out: ContainerMonitoringConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ClusterArn") is not None:
        out["cluster_arn"] = data["ClusterArn"]
    else:
        out["cluster_arn"] = ""
    if data.get("AttributeFilters") is not None:
        import capo_network_firewall.types.container_attributes

        out["attribute_filters"] = (
            capo_network_firewall.types.container_attributes._deserialize_cbor(
                data["AttributeFilters"]
            )
        )
    if data.get("AttributeFilterGroups") is not None:
        import capo_network_firewall.types.container_attribute_filter_groups

        out["attribute_filter_groups"] = (
            capo_network_firewall.types.container_attribute_filter_groups._deserialize_cbor(
                data["AttributeFilterGroups"]
            )
        )
    return out
