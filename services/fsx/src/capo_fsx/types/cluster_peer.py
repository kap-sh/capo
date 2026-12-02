"""Generated from Smithy shape ``com.amazonaws.fsx#ClusterPeer``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.allowed_svm_ids
    import capo_fsx.types.allowed_svm_mode
    import capo_fsx.types.cluster_peer_authentication_status
    import capo_fsx.types.cluster_peer_id
    import capo_fsx.types.cluster_peer_lifecycle
    import capo_fsx.types.cluster_peer_status
    import capo_fsx.types.customer_secrets_manager_arn
    import capo_fsx.types.file_system_id
    import capo_fsx.types.lifecycle_transition_reason
    import capo_fsx.types.peer_addresses
    import capo_fsx.types.peer_cluster_name
    import capo_fsx.types.resource_arn
    import capo_fsx.types.tags
    import capo_fsx.types.uuid


class ClusterPeer(TypedDict, closed=True):
    resource_arn: NotRequired["capo_fsx.types.resource_arn.ResourceARN"]
    cluster_peer_id: NotRequired["capo_fsx.types.cluster_peer_id.ClusterPeerId"]
    """<p>The system-generated, unique ID of the cluster peer.</p>"""
    file_system_id: NotRequired["capo_fsx.types.file_system_id.FileSystemId"]
    """<p>The globally unique ID of the file system, assigned by Amazon FSx.</p>"""
    lifecycle: NotRequired["capo_fsx.types.cluster_peer_lifecycle.ClusterPeerLifecycle"]
    """<p>The lifecycle status of the cluster peer can be one of the following:</p> <ul> <li> <p> <code>CREATED</code> – The cluster peer is fully available for use.</p> </li> <li> <p> <code>CREATING</code> – Amazon FSx is creating the cluster peer.</p> </li> <li> <p> <code>DELETING</code> – Amazon FSx is deleting the cluster peer.</p> </li> <li> <p> <code>FAILED</code> – Amazon FSx was unable to create the cluster peer.</p> </li> </ul>"""
    lifecycle_transition_reason: NotRequired[
        "capo_fsx.types.lifecycle_transition_reason.LifecycleTransitionReason"
    ]
    """<p>The reason why the cluster peer lifecycle status changed.</p>"""
    tags: NotRequired["capo_fsx.types.tags.Tags"]
    peer_addresses: NotRequired["capo_fsx.types.peer_addresses.PeerAddresses"]
    """<p>The IP addresses of the intercluster logical interfaces (LIFs) on the peer cluster.</p>"""
    peer_cluster_name: NotRequired["capo_fsx.types.peer_cluster_name.PeerClusterName"]
    """<p>The name that the file system uses to identify the peer cluster.</p>"""
    passphrase_secret_arn: NotRequired[
        "capo_fsx.types.customer_secrets_manager_arn.CustomerSecretsManagerARN"
    ]
    """<p>The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret containing the cluster peering passphrase.</p>"""
    allowed_svm_mode: NotRequired["capo_fsx.types.allowed_svm_mode.AllowedSvmMode"]
    """<p>Indicates which SVMs on the file system are preauthorized for SVM peering with the peer cluster.</p>"""
    allowed_svm_ids: NotRequired["capo_fsx.types.allowed_svm_ids.AllowedSvmIds"]
    """<p>The IDs of the SVMs on the file system that are preauthorized for SVM peering with the peer cluster, if <code>AllowedSvmMode</code> is <code>SPECIFIED</code>.</p>"""
    status: NotRequired["capo_fsx.types.cluster_peer_status.ClusterPeerStatus"]
    """<p>The status of the connection to the peer cluster.</p>"""
    uuid: NotRequired["capo_fsx.types.uuid.UUID"]
    """<p>The cluster peer's universally unique identifier (UUID).</p>"""
    authentication_status: NotRequired[
        "capo_fsx.types.cluster_peer_authentication_status.ClusterPeerAuthenticationStatus"
    ]
    """<p>The authentication status of the cluster peer relationship.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ClusterPeer) -> dict:
    out: dict = {}
    if "resource_arn" in value:
        out["ResourceARN"] = value["resource_arn"]
    if "cluster_peer_id" in value:
        out["ClusterPeerId"] = value["cluster_peer_id"]
    if "file_system_id" in value:
        out["FileSystemId"] = value["file_system_id"]
    if "lifecycle" in value:
        import capo_fsx.types.cluster_peer_lifecycle

        out["Lifecycle"] = capo_fsx.types.cluster_peer_lifecycle.serialize_aws_json_1_1(
            value["lifecycle"]
        )
    if "lifecycle_transition_reason" in value:
        import capo_fsx.types.lifecycle_transition_reason

        out["LifecycleTransitionReason"] = (
            capo_fsx.types.lifecycle_transition_reason.serialize_aws_json_1_1(
                value["lifecycle_transition_reason"]
            )
        )
    if "tags" in value:
        import capo_fsx.types.tags

        out["Tags"] = capo_fsx.types.tags.serialize_aws_json_1_1(value["tags"])
    if "peer_addresses" in value:
        import capo_fsx.types.peer_addresses

        out["PeerAddresses"] = capo_fsx.types.peer_addresses.serialize_aws_json_1_1(
            value["peer_addresses"]
        )
    if "peer_cluster_name" in value:
        out["PeerClusterName"] = value["peer_cluster_name"]
    if "passphrase_secret_arn" in value:
        out["PassphraseSecretArn"] = value["passphrase_secret_arn"]
    if "allowed_svm_mode" in value:
        import capo_fsx.types.allowed_svm_mode

        out["AllowedSvmMode"] = capo_fsx.types.allowed_svm_mode.serialize_aws_json_1_1(
            value["allowed_svm_mode"]
        )
    if "allowed_svm_ids" in value:
        import capo_fsx.types.allowed_svm_ids

        out["AllowedSvmIds"] = capo_fsx.types.allowed_svm_ids.serialize_aws_json_1_1(
            value["allowed_svm_ids"]
        )
    if "status" in value:
        out["Status"] = value["status"]
    if "uuid" in value:
        out["UUID"] = value["uuid"]
    if "authentication_status" in value:
        import capo_fsx.types.cluster_peer_authentication_status

        out["AuthenticationStatus"] = (
            capo_fsx.types.cluster_peer_authentication_status.serialize_aws_json_1_1(
                value["authentication_status"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> ClusterPeer:
    out: ClusterPeer = {}  # type: ignore[typeddict-item]
    if data.get("ResourceARN") is not None:
        out["resource_arn"] = data["ResourceARN"]
    if data.get("ClusterPeerId") is not None:
        out["cluster_peer_id"] = data["ClusterPeerId"]
    if data.get("FileSystemId") is not None:
        out["file_system_id"] = data["FileSystemId"]
    if data.get("Lifecycle") is not None:
        import capo_fsx.types.cluster_peer_lifecycle

        out["lifecycle"] = (
            capo_fsx.types.cluster_peer_lifecycle.deserialize_aws_json_1_1(
                data["Lifecycle"]
            )
        )
    if data.get("LifecycleTransitionReason") is not None:
        import capo_fsx.types.lifecycle_transition_reason

        out["lifecycle_transition_reason"] = (
            capo_fsx.types.lifecycle_transition_reason.deserialize_aws_json_1_1(
                data["LifecycleTransitionReason"]
            )
        )
    if data.get("Tags") is not None:
        import capo_fsx.types.tags

        out["tags"] = capo_fsx.types.tags.deserialize_aws_json_1_1(data["Tags"])
    if data.get("PeerAddresses") is not None:
        import capo_fsx.types.peer_addresses

        out["peer_addresses"] = capo_fsx.types.peer_addresses.deserialize_aws_json_1_1(
            data["PeerAddresses"]
        )
    if data.get("PeerClusterName") is not None:
        out["peer_cluster_name"] = data["PeerClusterName"]
    if data.get("PassphraseSecretArn") is not None:
        out["passphrase_secret_arn"] = data["PassphraseSecretArn"]
    if data.get("AllowedSvmMode") is not None:
        import capo_fsx.types.allowed_svm_mode

        out["allowed_svm_mode"] = (
            capo_fsx.types.allowed_svm_mode.deserialize_aws_json_1_1(
                data["AllowedSvmMode"]
            )
        )
    if data.get("AllowedSvmIds") is not None:
        import capo_fsx.types.allowed_svm_ids

        out["allowed_svm_ids"] = (
            capo_fsx.types.allowed_svm_ids.deserialize_aws_json_1_1(
                data["AllowedSvmIds"]
            )
        )
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("UUID") is not None:
        out["uuid"] = data["UUID"]
    if data.get("AuthenticationStatus") is not None:
        import capo_fsx.types.cluster_peer_authentication_status

        out["authentication_status"] = (
            capo_fsx.types.cluster_peer_authentication_status.deserialize_aws_json_1_1(
                data["AuthenticationStatus"]
            )
        )
    return out
