"""Generated from Smithy shape ``com.amazonaws.datasync#DescribeLocationObjectStorageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datasync.types.agent_arn_list
    import capo_datasync.types.cmk_secret_config
    import capo_datasync.types.custom_secret_config
    import capo_datasync.types.location_arn
    import capo_datasync.types.location_uri
    import capo_datasync.types.managed_secret_config
    import capo_datasync.types.object_storage_access_key
    import capo_datasync.types.object_storage_certificate
    import capo_datasync.types.object_storage_federated_identity_config
    import capo_datasync.types.object_storage_server_port
    import capo_datasync.types.object_storage_server_protocol
    import capo_datasync.types.time


class DescribeLocationObjectStorageResponse(TypedDict, closed=True):
    location_arn: NotRequired["capo_datasync.types.location_arn.LocationArn"]
    """<p>The ARN of the object storage system location.</p>"""
    location_uri: NotRequired["capo_datasync.types.location_uri.LocationUri"]
    """<p>The URI of the object storage system location.</p>"""
    access_key: NotRequired[
        "capo_datasync.types.object_storage_access_key.ObjectStorageAccessKey"
    ]
    """<p>The access key (for example, a user name) required to authenticate with the object storage system.</p>"""
    federated_identity: NotRequired[
        "capo_datasync.types.object_storage_federated_identity_config.ObjectStorageFederatedIdentityConfig"
    ]
    """<p>The federated identity configuration that DataSync uses to access your object storage using an OpenID Connect (OIDC) token.</p>"""
    server_port: NotRequired[
        "capo_datasync.types.object_storage_server_port.ObjectStorageServerPort"
    ]
    """<p>The port that your object storage server accepts inbound network traffic on (for example, port 443).</p>"""
    server_protocol: NotRequired[
        "capo_datasync.types.object_storage_server_protocol.ObjectStorageServerProtocol"
    ]
    """<p>The protocol that your object storage system uses to communicate.</p>"""
    agent_arns: NotRequired["capo_datasync.types.agent_arn_list.AgentArnList"]
    """<p>The ARNs of the DataSync agents that can connect with your object storage system.</p>"""
    creation_time: NotRequired["capo_datasync.types.time.Time"]
    """<p>The time that the location was created.</p>"""
    server_certificate: NotRequired[
        "capo_datasync.types.object_storage_certificate.ObjectStorageCertificate"
    ]
    """<p>The certificate chain for DataSync to authenticate with your object storage system if the system uses a private or self-signed certificate authority (CA).</p>"""
    managed_secret_config: NotRequired[
        "capo_datasync.types.managed_secret_config.ManagedSecretConfig"
    ]
    """<p>Describes configuration information for a DataSync-managed secret, such as an authentication token or set of credentials that DataSync uses to access a specific transfer location. DataSync uses the default Amazon Web Services-managed KMS key to encrypt this secret in Secrets Manager.</p>"""
    cmk_secret_config: NotRequired[
        "capo_datasync.types.cmk_secret_config.CmkSecretConfig"
    ]
    """<p>Describes configuration information for a DataSync-managed secret, such as an authentication token or set of credentials that DataSync uses to access a specific transfer location, and a customer-managed KMS key.</p>"""
    custom_secret_config: NotRequired[
        "capo_datasync.types.custom_secret_config.CustomSecretConfig"
    ]
    """<p>Describes configuration information for a customer-managed secret, such as an authentication token or set of credentials that DataSync uses to access a specific transfer location, and a customer-managed Identity and Access Management (IAM) role that provides access to the secret.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeLocationObjectStorageResponse:
    out: DescribeLocationObjectStorageResponse = {}  # type: ignore[typeddict-item]
    if data.get("LocationArn") is not None:
        out["location_arn"] = data["LocationArn"]
    if data.get("LocationUri") is not None:
        out["location_uri"] = data["LocationUri"]
    if data.get("AccessKey") is not None:
        out["access_key"] = data["AccessKey"]
    if data.get("FederatedIdentity") is not None:
        import capo_datasync.types.object_storage_federated_identity_config

        out["federated_identity"] = (
            capo_datasync.types.object_storage_federated_identity_config._deserialize_aws_json_1_1(
                data["FederatedIdentity"]
            )
        )
    if data.get("ServerPort") is not None:
        out["server_port"] = data["ServerPort"]
    if data.get("ServerProtocol") is not None:
        import capo_datasync.types.object_storage_server_protocol

        out["server_protocol"] = (
            capo_datasync.types.object_storage_server_protocol._deserialize_aws_json_1_1(
                data["ServerProtocol"]
            )
        )
    if data.get("AgentArns") is not None:
        import capo_datasync.types.agent_arn_list

        out["agent_arns"] = (
            capo_datasync.types.agent_arn_list._deserialize_aws_json_1_1(
                data["AgentArns"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_datasync.types.time

        out["creation_time"] = capo_datasync.types.time._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("ServerCertificate") is not None:
        import capo_datasync.types.object_storage_certificate

        out["server_certificate"] = (
            capo_datasync.types.object_storage_certificate._deserialize_aws_json_1_1(
                data["ServerCertificate"]
            )
        )
    if data.get("ManagedSecretConfig") is not None:
        import capo_datasync.types.managed_secret_config

        out["managed_secret_config"] = (
            capo_datasync.types.managed_secret_config._deserialize_aws_json_1_1(
                data["ManagedSecretConfig"]
            )
        )
    if data.get("CmkSecretConfig") is not None:
        import capo_datasync.types.cmk_secret_config

        out["cmk_secret_config"] = (
            capo_datasync.types.cmk_secret_config._deserialize_aws_json_1_1(
                data["CmkSecretConfig"]
            )
        )
    if data.get("CustomSecretConfig") is not None:
        import capo_datasync.types.custom_secret_config

        out["custom_secret_config"] = (
            capo_datasync.types.custom_secret_config._deserialize_aws_json_1_1(
                data["CustomSecretConfig"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeLocationObjectStorageResponse:
    out: DescribeLocationObjectStorageResponse = {}  # type: ignore[typeddict-item]
    if data.get("LocationArn") is not None:
        out["location_arn"] = data["LocationArn"]
    if data.get("LocationUri") is not None:
        out["location_uri"] = data["LocationUri"]
    if data.get("AccessKey") is not None:
        out["access_key"] = data["AccessKey"]
    if data.get("FederatedIdentity") is not None:
        import capo_datasync.types.object_storage_federated_identity_config

        out["federated_identity"] = (
            capo_datasync.types.object_storage_federated_identity_config._deserialize_cbor(
                data["FederatedIdentity"]
            )
        )
    if data.get("ServerPort") is not None:
        out["server_port"] = data["ServerPort"]
    if data.get("ServerProtocol") is not None:
        import capo_datasync.types.object_storage_server_protocol

        out["server_protocol"] = (
            capo_datasync.types.object_storage_server_protocol._deserialize_cbor(
                data["ServerProtocol"]
            )
        )
    if data.get("AgentArns") is not None:
        import capo_datasync.types.agent_arn_list

        out["agent_arns"] = capo_datasync.types.agent_arn_list._deserialize_cbor(
            data["AgentArns"]
        )
    if data.get("CreationTime") is not None:
        import capo_datasync.types.time

        out["creation_time"] = capo_datasync.types.time._deserialize_cbor(
            data["CreationTime"]
        )
    if data.get("ServerCertificate") is not None:
        import capo_datasync.types.object_storage_certificate

        out["server_certificate"] = (
            capo_datasync.types.object_storage_certificate._deserialize_cbor(
                data["ServerCertificate"]
            )
        )
    if data.get("ManagedSecretConfig") is not None:
        import capo_datasync.types.managed_secret_config

        out["managed_secret_config"] = (
            capo_datasync.types.managed_secret_config._deserialize_cbor(
                data["ManagedSecretConfig"]
            )
        )
    if data.get("CmkSecretConfig") is not None:
        import capo_datasync.types.cmk_secret_config

        out["cmk_secret_config"] = (
            capo_datasync.types.cmk_secret_config._deserialize_cbor(
                data["CmkSecretConfig"]
            )
        )
    if data.get("CustomSecretConfig") is not None:
        import capo_datasync.types.custom_secret_config

        out["custom_secret_config"] = (
            capo_datasync.types.custom_secret_config._deserialize_cbor(
                data["CustomSecretConfig"]
            )
        )
    return out
