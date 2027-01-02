"""Generated from Smithy shape ``com.amazonaws.cloudhsmv2#Cluster``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudhsm_v2.types.backup_id
    import capo_cloudhsm_v2.types.backup_policy
    import capo_cloudhsm_v2.types.backup_retention_policy
    import capo_cloudhsm_v2.types.certificates
    import capo_cloudhsm_v2.types.cluster_id
    import capo_cloudhsm_v2.types.cluster_mode
    import capo_cloudhsm_v2.types.cluster_state
    import capo_cloudhsm_v2.types.external_subnet_mapping
    import capo_cloudhsm_v2.types.hsm_type
    import capo_cloudhsm_v2.types.hsms
    import capo_cloudhsm_v2.types.network_type
    import capo_cloudhsm_v2.types.pre_co_password
    import capo_cloudhsm_v2.types.security_group
    import capo_cloudhsm_v2.types.state_message
    import capo_cloudhsm_v2.types.tag_list
    import capo_cloudhsm_v2.types.timestamp
    import capo_cloudhsm_v2.types.vpc_id


class Cluster(TypedDict, closed=True):
    backup_policy: NotRequired["capo_cloudhsm_v2.types.backup_policy.BackupPolicy"]
    """<p>The cluster's backup policy.</p>"""
    backup_retention_policy: NotRequired[
        "capo_cloudhsm_v2.types.backup_retention_policy.BackupRetentionPolicy"
    ]
    """<p>A policy that defines how the service retains backups.</p>"""
    cluster_id: NotRequired["capo_cloudhsm_v2.types.cluster_id.ClusterId"]
    """<p>The cluster's identifier (ID).</p>"""
    create_timestamp: NotRequired["capo_cloudhsm_v2.types.timestamp.Timestamp"]
    """<p>The date and time when the cluster was created.</p>"""
    hsms: NotRequired["capo_cloudhsm_v2.types.hsms.Hsms"]
    """<p>Contains information about the HSMs in the cluster.</p>"""
    hsm_type: NotRequired["capo_cloudhsm_v2.types.hsm_type.HsmType"]
    """<p>The type of HSM that the cluster contains.</p>"""
    hsm_type_rollback_expiration: NotRequired[
        "capo_cloudhsm_v2.types.timestamp.Timestamp"
    ]
    """<p>The timestamp until when the cluster can be rolled back to its original HSM type.</p>"""
    pre_co_password: NotRequired["capo_cloudhsm_v2.types.pre_co_password.PreCoPassword"]
    """<p>The default password for the cluster's Pre-Crypto Officer (PRECO) user.</p>"""
    security_group: NotRequired["capo_cloudhsm_v2.types.security_group.SecurityGroup"]
    """<p>The identifier (ID) of the cluster's security group.</p>"""
    source_backup_id: NotRequired["capo_cloudhsm_v2.types.backup_id.BackupId"]
    """<p>The identifier (ID) of the backup used to create the cluster. This value exists only when the cluster was created from a backup.</p>"""
    state: NotRequired["capo_cloudhsm_v2.types.cluster_state.ClusterState"]
    """<p>The cluster's state.</p>"""
    state_message: NotRequired["capo_cloudhsm_v2.types.state_message.StateMessage"]
    """<p>A description of the cluster's state.</p>"""
    subnet_mapping: NotRequired[
        "capo_cloudhsm_v2.types.external_subnet_mapping.ExternalSubnetMapping"
    ]
    """<p>A map from availability zone to the cluster’s subnet in that availability zone.</p>"""
    vpc_id: NotRequired["capo_cloudhsm_v2.types.vpc_id.VpcId"]
    """<p>The identifier (ID) of the virtual private cloud (VPC) that contains the cluster.</p>"""
    network_type: NotRequired["capo_cloudhsm_v2.types.network_type.NetworkType"]
    """<p>The cluster's NetworkType can be IPv4 (the default) or DUALSTACK. The IPv4 NetworkType restricts communication between your application and the hardware security modules (HSMs) to the IPv4 protocol only. The DUALSTACK NetworkType enables communication over both IPv4 and IPv6 protocols. To use DUALSTACK, configure your virtual private cloud (VPC) and subnets to support both IPv4 and IPv6. This configuration involves adding IPv6 Classless Inter-Domain Routing (CIDR) blocks to the existing IPv4 CIDR blocks in your subnets. The NetworkType you choose affects the network addressing options for your cluster. DUALSTACK provides more flexibility by supporting both IPv4 and IPv6 communication.</p>"""
    certificates: NotRequired["capo_cloudhsm_v2.types.certificates.Certificates"]
    """<p>Contains one or more certificates or a certificate signing request (CSR).</p>"""
    tag_list: NotRequired["capo_cloudhsm_v2.types.tag_list.TagList"]
    """<p>The list of tags for the cluster.</p>"""
    mode: NotRequired["capo_cloudhsm_v2.types.cluster_mode.ClusterMode"]
    """<p>The mode of the cluster.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Cluster:
    out: Cluster = {}  # type: ignore[typeddict-item]
    if data.get("BackupPolicy") is not None:
        import capo_cloudhsm_v2.types.backup_policy

        out["backup_policy"] = (
            capo_cloudhsm_v2.types.backup_policy._deserialize_aws_json_1_1(
                data["BackupPolicy"]
            )
        )
    if data.get("BackupRetentionPolicy") is not None:
        import capo_cloudhsm_v2.types.backup_retention_policy

        out["backup_retention_policy"] = (
            capo_cloudhsm_v2.types.backup_retention_policy._deserialize_aws_json_1_1(
                data["BackupRetentionPolicy"]
            )
        )
    if data.get("ClusterId") is not None:
        out["cluster_id"] = data["ClusterId"]
    if data.get("CreateTimestamp") is not None:
        import capo_cloudhsm_v2.types.timestamp

        out["create_timestamp"] = (
            capo_cloudhsm_v2.types.timestamp._deserialize_aws_json_1_1(
                data["CreateTimestamp"]
            )
        )
    if data.get("Hsms") is not None:
        import capo_cloudhsm_v2.types.hsms

        out["hsms"] = capo_cloudhsm_v2.types.hsms._deserialize_aws_json_1_1(
            data["Hsms"]
        )
    if data.get("HsmType") is not None:
        out["hsm_type"] = data["HsmType"]
    if data.get("HsmTypeRollbackExpiration") is not None:
        import capo_cloudhsm_v2.types.timestamp

        out["hsm_type_rollback_expiration"] = (
            capo_cloudhsm_v2.types.timestamp._deserialize_aws_json_1_1(
                data["HsmTypeRollbackExpiration"]
            )
        )
    if data.get("PreCoPassword") is not None:
        out["pre_co_password"] = data["PreCoPassword"]
    if data.get("SecurityGroup") is not None:
        out["security_group"] = data["SecurityGroup"]
    if data.get("SourceBackupId") is not None:
        out["source_backup_id"] = data["SourceBackupId"]
    if data.get("State") is not None:
        import capo_cloudhsm_v2.types.cluster_state

        out["state"] = capo_cloudhsm_v2.types.cluster_state._deserialize_aws_json_1_1(
            data["State"]
        )
    if data.get("StateMessage") is not None:
        out["state_message"] = data["StateMessage"]
    if data.get("SubnetMapping") is not None:
        import capo_cloudhsm_v2.types.external_subnet_mapping

        out["subnet_mapping"] = (
            capo_cloudhsm_v2.types.external_subnet_mapping._deserialize_aws_json_1_1(
                data["SubnetMapping"]
            )
        )
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    if data.get("NetworkType") is not None:
        import capo_cloudhsm_v2.types.network_type

        out["network_type"] = (
            capo_cloudhsm_v2.types.network_type._deserialize_aws_json_1_1(
                data["NetworkType"]
            )
        )
    if data.get("Certificates") is not None:
        import capo_cloudhsm_v2.types.certificates

        out["certificates"] = (
            capo_cloudhsm_v2.types.certificates._deserialize_aws_json_1_1(
                data["Certificates"]
            )
        )
    if data.get("TagList") is not None:
        import capo_cloudhsm_v2.types.tag_list

        out["tag_list"] = capo_cloudhsm_v2.types.tag_list._deserialize_aws_json_1_1(
            data["TagList"]
        )
    if data.get("Mode") is not None:
        import capo_cloudhsm_v2.types.cluster_mode

        out["mode"] = capo_cloudhsm_v2.types.cluster_mode._deserialize_aws_json_1_1(
            data["Mode"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> Cluster:
    out: Cluster = {}  # type: ignore[typeddict-item]
    if data.get("BackupPolicy") is not None:
        import capo_cloudhsm_v2.types.backup_policy

        out["backup_policy"] = capo_cloudhsm_v2.types.backup_policy._deserialize_cbor(
            data["BackupPolicy"]
        )
    if data.get("BackupRetentionPolicy") is not None:
        import capo_cloudhsm_v2.types.backup_retention_policy

        out["backup_retention_policy"] = (
            capo_cloudhsm_v2.types.backup_retention_policy._deserialize_cbor(
                data["BackupRetentionPolicy"]
            )
        )
    if data.get("ClusterId") is not None:
        out["cluster_id"] = data["ClusterId"]
    if data.get("CreateTimestamp") is not None:
        import capo_cloudhsm_v2.types.timestamp

        out["create_timestamp"] = capo_cloudhsm_v2.types.timestamp._deserialize_cbor(
            data["CreateTimestamp"]
        )
    if data.get("Hsms") is not None:
        import capo_cloudhsm_v2.types.hsms

        out["hsms"] = capo_cloudhsm_v2.types.hsms._deserialize_cbor(data["Hsms"])
    if data.get("HsmType") is not None:
        out["hsm_type"] = data["HsmType"]
    if data.get("HsmTypeRollbackExpiration") is not None:
        import capo_cloudhsm_v2.types.timestamp

        out["hsm_type_rollback_expiration"] = (
            capo_cloudhsm_v2.types.timestamp._deserialize_cbor(
                data["HsmTypeRollbackExpiration"]
            )
        )
    if data.get("PreCoPassword") is not None:
        out["pre_co_password"] = data["PreCoPassword"]
    if data.get("SecurityGroup") is not None:
        out["security_group"] = data["SecurityGroup"]
    if data.get("SourceBackupId") is not None:
        out["source_backup_id"] = data["SourceBackupId"]
    if data.get("State") is not None:
        import capo_cloudhsm_v2.types.cluster_state

        out["state"] = capo_cloudhsm_v2.types.cluster_state._deserialize_cbor(
            data["State"]
        )
    if data.get("StateMessage") is not None:
        out["state_message"] = data["StateMessage"]
    if data.get("SubnetMapping") is not None:
        import capo_cloudhsm_v2.types.external_subnet_mapping

        out["subnet_mapping"] = (
            capo_cloudhsm_v2.types.external_subnet_mapping._deserialize_cbor(
                data["SubnetMapping"]
            )
        )
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    if data.get("NetworkType") is not None:
        import capo_cloudhsm_v2.types.network_type

        out["network_type"] = capo_cloudhsm_v2.types.network_type._deserialize_cbor(
            data["NetworkType"]
        )
    if data.get("Certificates") is not None:
        import capo_cloudhsm_v2.types.certificates

        out["certificates"] = capo_cloudhsm_v2.types.certificates._deserialize_cbor(
            data["Certificates"]
        )
    if data.get("TagList") is not None:
        import capo_cloudhsm_v2.types.tag_list

        out["tag_list"] = capo_cloudhsm_v2.types.tag_list._deserialize_cbor(
            data["TagList"]
        )
    if data.get("Mode") is not None:
        import capo_cloudhsm_v2.types.cluster_mode

        out["mode"] = capo_cloudhsm_v2.types.cluster_mode._deserialize_cbor(
            data["Mode"]
        )
    return out
