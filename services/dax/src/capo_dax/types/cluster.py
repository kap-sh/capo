"""Generated from Smithy shape ``com.amazonaws.dax#Cluster``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dax.types.cluster_endpoint_encryption_type
    import capo_dax.types.endpoint
    import capo_dax.types.integer_optional
    import capo_dax.types.network_type
    import capo_dax.types.node_identifier_list
    import capo_dax.types.node_list
    import capo_dax.types.notification_configuration
    import capo_dax.types.parameter_group_status
    import capo_dax.types.security_group_membership_list
    import capo_dax.types.sse_description
    import capo_dax.types.string


class Cluster(TypedDict, closed=True):
    cluster_name: NotRequired["capo_dax.types.string.String"]
    """<p>The name of the DAX cluster.</p>"""
    description: NotRequired["capo_dax.types.string.String"]
    """<p>The description of the cluster.</p>"""
    cluster_arn: NotRequired["capo_dax.types.string.String"]
    """<p>The Amazon Resource Name (ARN) that uniquely identifies the cluster. </p>"""
    total_nodes: NotRequired["capo_dax.types.integer_optional.IntegerOptional"]
    """<p>The total number of nodes in the cluster.</p>"""
    active_nodes: NotRequired["capo_dax.types.integer_optional.IntegerOptional"]
    """<p>The number of nodes in the cluster that are active (i.e., capable of serving requests).</p>"""
    node_type: NotRequired["capo_dax.types.string.String"]
    """<p>The node type for the nodes in the cluster. (All nodes in a DAX cluster are of the same type.)</p>"""
    status: NotRequired["capo_dax.types.string.String"]
    """<p>The current status of the cluster.</p>"""
    cluster_discovery_endpoint: NotRequired["capo_dax.types.endpoint.Endpoint"]
    """<p>The endpoint for this DAX cluster, consisting of a DNS name, a port number, and a URL. Applications should use the URL to configure the DAX client to find their cluster.</p>"""
    node_ids_to_remove: NotRequired[
        "capo_dax.types.node_identifier_list.NodeIdentifierList"
    ]
    """<p>A list of nodes to be removed from the cluster.</p>"""
    nodes: NotRequired["capo_dax.types.node_list.NodeList"]
    """<p>A list of nodes that are currently in the cluster.</p>"""
    preferred_maintenance_window: NotRequired["capo_dax.types.string.String"]
    """<p>A range of time when maintenance of DAX cluster software will be performed. For example: <code>sun:01:00-sun:09:00</code>. Cluster maintenance normally takes less than 30 minutes, and is performed automatically within the maintenance window.</p>"""
    notification_configuration: NotRequired[
        "capo_dax.types.notification_configuration.NotificationConfiguration"
    ]
    """<p>Describes a notification topic and its status. Notification topics are used for publishing DAX events to subscribers using Amazon Simple Notification Service (SNS).</p>"""
    subnet_group: NotRequired["capo_dax.types.string.String"]
    """<p>The subnet group where the DAX cluster is running.</p>"""
    security_groups: NotRequired[
        "capo_dax.types.security_group_membership_list.SecurityGroupMembershipList"
    ]
    """<p>A list of security groups, and the status of each, for the nodes in the cluster.</p>"""
    iam_role_arn: NotRequired["capo_dax.types.string.String"]
    """<p>A valid Amazon Resource Name (ARN) that identifies an IAM role. At runtime, DAX will assume this role and use the role's permissions to access DynamoDB on your behalf.</p>"""
    parameter_group: NotRequired[
        "capo_dax.types.parameter_group_status.ParameterGroupStatus"
    ]
    """<p>The parameter group being used by nodes in the cluster.</p>"""
    sse_description: NotRequired["capo_dax.types.sse_description.SSEDescription"]
    """<p>The description of the server-side encryption status on the specified DAX cluster.</p>"""
    cluster_endpoint_encryption_type: NotRequired[
        "capo_dax.types.cluster_endpoint_encryption_type.ClusterEndpointEncryptionType"
    ]
    """<p>The type of encryption supported by the cluster's endpoint. Values are:</p> <ul> <li> <p> <code>NONE</code> for no encryption</p> <p> <code>TLS</code> for Transport Layer Security</p> </li> </ul>"""
    network_type: NotRequired["capo_dax.types.network_type.NetworkType"]
    """<p>The IP address type of the cluster. Values are:</p> <ul> <li> <p> <code>ipv4</code> - IPv4 addresses only</p> </li> <li> <p> <code>ipv6</code> - IPv6 addresses only</p> </li> <li> <p> <code>dual_stack</code> - Both IPv4 and IPv6 addresses</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Cluster:
    out: Cluster = {}  # type: ignore[typeddict-item]
    if data.get("ClusterName") is not None:
        out["cluster_name"] = data["ClusterName"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("ClusterArn") is not None:
        out["cluster_arn"] = data["ClusterArn"]
    if data.get("TotalNodes") is not None:
        out["total_nodes"] = data["TotalNodes"]
    if data.get("ActiveNodes") is not None:
        out["active_nodes"] = data["ActiveNodes"]
    if data.get("NodeType") is not None:
        out["node_type"] = data["NodeType"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("ClusterDiscoveryEndpoint") is not None:
        import capo_dax.types.endpoint

        out["cluster_discovery_endpoint"] = (
            capo_dax.types.endpoint._deserialize_aws_json_1_1(
                data["ClusterDiscoveryEndpoint"]
            )
        )
    if data.get("NodeIdsToRemove") is not None:
        import capo_dax.types.node_identifier_list

        out["node_ids_to_remove"] = (
            capo_dax.types.node_identifier_list._deserialize_aws_json_1_1(
                data["NodeIdsToRemove"]
            )
        )
    if data.get("Nodes") is not None:
        import capo_dax.types.node_list

        out["nodes"] = capo_dax.types.node_list._deserialize_aws_json_1_1(data["Nodes"])
    if data.get("PreferredMaintenanceWindow") is not None:
        out["preferred_maintenance_window"] = data["PreferredMaintenanceWindow"]
    if data.get("NotificationConfiguration") is not None:
        import capo_dax.types.notification_configuration

        out["notification_configuration"] = (
            capo_dax.types.notification_configuration._deserialize_aws_json_1_1(
                data["NotificationConfiguration"]
            )
        )
    if data.get("SubnetGroup") is not None:
        out["subnet_group"] = data["SubnetGroup"]
    if data.get("SecurityGroups") is not None:
        import capo_dax.types.security_group_membership_list

        out["security_groups"] = (
            capo_dax.types.security_group_membership_list._deserialize_aws_json_1_1(
                data["SecurityGroups"]
            )
        )
    if data.get("IamRoleArn") is not None:
        out["iam_role_arn"] = data["IamRoleArn"]
    if data.get("ParameterGroup") is not None:
        import capo_dax.types.parameter_group_status

        out["parameter_group"] = (
            capo_dax.types.parameter_group_status._deserialize_aws_json_1_1(
                data["ParameterGroup"]
            )
        )
    if data.get("SSEDescription") is not None:
        import capo_dax.types.sse_description

        out["sse_description"] = (
            capo_dax.types.sse_description._deserialize_aws_json_1_1(
                data["SSEDescription"]
            )
        )
    if data.get("ClusterEndpointEncryptionType") is not None:
        import capo_dax.types.cluster_endpoint_encryption_type

        out["cluster_endpoint_encryption_type"] = (
            capo_dax.types.cluster_endpoint_encryption_type._deserialize_aws_json_1_1(
                data["ClusterEndpointEncryptionType"]
            )
        )
    if data.get("NetworkType") is not None:
        import capo_dax.types.network_type

        out["network_type"] = capo_dax.types.network_type._deserialize_aws_json_1_1(
            data["NetworkType"]
        )
    return out
