"""Generated from Smithy shape ``com.amazonaws.fsx#CreateClusterPeerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.allowed_svm_ids
    import capo_fsx.types.allowed_svm_mode
    import capo_fsx.types.client_request_token
    import capo_fsx.types.customer_secrets_manager_arn
    import capo_fsx.types.file_system_id
    import capo_fsx.types.peer_addresses
    import capo_fsx.types.peer_cluster_name
    import capo_fsx.types.tags


class CreateClusterPeerRequest(TypedDict, closed=True):
    client_request_token: NotRequired[
        "capo_fsx.types.client_request_token.ClientRequestToken"
    ]
    file_system_id: NotRequired["capo_fsx.types.file_system_id.FileSystemId"]
    """<p>Specifies the ID of the Amazon FSx for NetApp ONTAP file system on which to create the cluster peer relationship.</p>"""
    peer_addresses: NotRequired["capo_fsx.types.peer_addresses.PeerAddresses"]
    """<p>Specifies the IP addresses of the intercluster logical interfaces (LIFs) on the peer cluster.</p>"""
    passphrase_secret_arn: NotRequired[
        "capo_fsx.types.customer_secrets_manager_arn.CustomerSecretsManagerARN"
    ]
    """<p>Specifies the Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret containing the cluster peering passphrase. Store the passphrase as a plaintext secret value, not as a key-value pair. The secret must be in the same Amazon Web Services Region as the file system. You must use the same passphrase when you create the cluster peer relationship on the peer cluster.</p>"""
    peer_cluster_name: NotRequired["capo_fsx.types.peer_cluster_name.PeerClusterName"]
    """<p>Specifies the name that the file system uses to identify the peer cluster.</p>"""
    allowed_svm_mode: NotRequired["capo_fsx.types.allowed_svm_mode.AllowedSvmMode"]
    """<p>Specifies which SVMs on the file system are preauthorized for SVM peering with the peer cluster.</p> <ul> <li> <p> <code>ALL</code> – All SVMs on the file system are preauthorized. You can't specify <code>AllowedSvmIds</code> along with this property.</p> </li> <li> <p> <code>NONE</code> – No SVMs on the file system are preauthorized. You can't specify <code>AllowedSvmIds</code> along with this property.</p> </li> <li> <p> <code>SPECIFIED</code> – Only the SVMs in <code>AllowedSvmIds</code> are preauthorized. You must specify <code>AllowedSvmIds</code> along with this property.</p> </li> </ul>"""
    allowed_svm_ids: NotRequired["capo_fsx.types.allowed_svm_ids.AllowedSvmIds"]
    """<p>Specifies the IDs of the SVMs on the file system that are preauthorized for SVM peering with the peer cluster. You can specify <code>AllowedSvmIds</code> only when <code>AllowedSvmMode</code> is <code>SPECIFIED</code>.</p>"""
    tags: NotRequired["capo_fsx.types.tags.Tags"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CreateClusterPeerRequest) -> dict:
    out: dict = {}
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "file_system_id" in value:
        out["FileSystemId"] = value["file_system_id"]
    if "peer_addresses" in value:
        import capo_fsx.types.peer_addresses

        out["PeerAddresses"] = capo_fsx.types.peer_addresses.serialize_aws_json_1_1(
            value["peer_addresses"]
        )
    if "passphrase_secret_arn" in value:
        out["PassphraseSecretArn"] = value["passphrase_secret_arn"]
    if "peer_cluster_name" in value:
        out["PeerClusterName"] = value["peer_cluster_name"]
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
    if "tags" in value:
        import capo_fsx.types.tags

        out["Tags"] = capo_fsx.types.tags.serialize_aws_json_1_1(value["tags"])
    return out


def deserialize_aws_json_1_1(data: dict) -> CreateClusterPeerRequest:
    out: CreateClusterPeerRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClientRequestToken") is not None:
        out["client_request_token"] = data["ClientRequestToken"]
    if data.get("FileSystemId") is not None:
        out["file_system_id"] = data["FileSystemId"]
    if data.get("PeerAddresses") is not None:
        import capo_fsx.types.peer_addresses

        out["peer_addresses"] = capo_fsx.types.peer_addresses.deserialize_aws_json_1_1(
            data["PeerAddresses"]
        )
    if data.get("PassphraseSecretArn") is not None:
        out["passphrase_secret_arn"] = data["PassphraseSecretArn"]
    if data.get("PeerClusterName") is not None:
        out["peer_cluster_name"] = data["PeerClusterName"]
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
    if data.get("Tags") is not None:
        import capo_fsx.types.tags

        out["tags"] = capo_fsx.types.tags.deserialize_aws_json_1_1(data["Tags"])
    return out
