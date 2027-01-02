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
def _deserialize_aws_json_1_1(data: dict) -> ClusterPeer:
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
            capo_fsx.types.cluster_peer_lifecycle._deserialize_aws_json_1_1(
                data["Lifecycle"]
            )
        )
    if data.get("LifecycleTransitionReason") is not None:
        import capo_fsx.types.lifecycle_transition_reason

        out["lifecycle_transition_reason"] = (
            capo_fsx.types.lifecycle_transition_reason._deserialize_aws_json_1_1(
                data["LifecycleTransitionReason"]
            )
        )
    if data.get("Tags") is not None:
        import capo_fsx.types.tags

        out["tags"] = capo_fsx.types.tags._deserialize_aws_json_1_1(data["Tags"])
    if data.get("PeerAddresses") is not None:
        import capo_fsx.types.peer_addresses

        out["peer_addresses"] = capo_fsx.types.peer_addresses._deserialize_aws_json_1_1(
            data["PeerAddresses"]
        )
    if data.get("PeerClusterName") is not None:
        out["peer_cluster_name"] = data["PeerClusterName"]
    if data.get("PassphraseSecretArn") is not None:
        out["passphrase_secret_arn"] = data["PassphraseSecretArn"]
    if data.get("AllowedSvmMode") is not None:
        import capo_fsx.types.allowed_svm_mode

        out["allowed_svm_mode"] = (
            capo_fsx.types.allowed_svm_mode._deserialize_aws_json_1_1(
                data["AllowedSvmMode"]
            )
        )
    if data.get("AllowedSvmIds") is not None:
        import capo_fsx.types.allowed_svm_ids

        out["allowed_svm_ids"] = (
            capo_fsx.types.allowed_svm_ids._deserialize_aws_json_1_1(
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
            capo_fsx.types.cluster_peer_authentication_status._deserialize_aws_json_1_1(
                data["AuthenticationStatus"]
            )
        )
    return out
