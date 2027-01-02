"""Generated from Smithy shape ``com.amazonaws.datasync#UpdateLocationHdfsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datasync.types.agent_arn_list
    import capo_datasync.types.cmk_secret_config
    import capo_datasync.types.custom_secret_config
    import capo_datasync.types.hdfs_authentication_type
    import capo_datasync.types.hdfs_block_size
    import capo_datasync.types.hdfs_name_node_list
    import capo_datasync.types.hdfs_replication_factor
    import capo_datasync.types.hdfs_subdirectory
    import capo_datasync.types.hdfs_user
    import capo_datasync.types.kerberos_keytab_file
    import capo_datasync.types.kerberos_krb5_conf_file
    import capo_datasync.types.kerberos_principal
    import capo_datasync.types.kms_key_provider_uri
    import capo_datasync.types.location_arn
    import capo_datasync.types.qop_configuration


class UpdateLocationHdfsRequest(TypedDict, closed=True):
    location_arn: "capo_datasync.types.location_arn.LocationArn"
    """<p>The Amazon Resource Name (ARN) of the source HDFS cluster location.</p>"""
    subdirectory: NotRequired["capo_datasync.types.hdfs_subdirectory.HdfsSubdirectory"]
    """<p>A subdirectory in the HDFS cluster. This subdirectory is used to read data from or write data to the HDFS cluster.</p>"""
    name_nodes: NotRequired["capo_datasync.types.hdfs_name_node_list.HdfsNameNodeList"]
    """<p>The NameNode that manages the HDFS namespace. The NameNode performs operations such as opening, closing, and renaming files and directories. The NameNode contains the information to map blocks of data to the DataNodes.</p> <p>The number of NameNodes you can specify depends on the task mode:</p> <ul> <li> <p> <b>Enhanced mode</b> – You can specify multiple NameNodes for HDFS High Availability (HA) configurations.</p> </li> <li> <p> <b>Basic mode</b> – You can specify only one NameNode.</p> </li> </ul>"""
    block_size: NotRequired["capo_datasync.types.hdfs_block_size.HdfsBlockSize"]
    """<p>The size of the data blocks to write into the HDFS cluster. </p>"""
    replication_factor: NotRequired[
        "capo_datasync.types.hdfs_replication_factor.HdfsReplicationFactor"
    ]
    """<p>The number of DataNodes to replicate the data to when writing to the HDFS cluster. </p>"""
    kms_key_provider_uri: NotRequired[
        "capo_datasync.types.kms_key_provider_uri.KmsKeyProviderUri"
    ]
    """<p>The URI of the HDFS cluster's Key Management Server (KMS). </p>"""
    qop_configuration: NotRequired[
        "capo_datasync.types.qop_configuration.QopConfiguration"
    ]
    """<p>The Quality of Protection (QOP) configuration specifies the Remote Procedure Call (RPC) and data transfer privacy settings configured on the Hadoop Distributed File System (HDFS) cluster. </p>"""
    authentication_type: NotRequired[
        "capo_datasync.types.hdfs_authentication_type.HdfsAuthenticationType"
    ]
    """<p>The type of authentication used to determine the identity of the user. </p>"""
    simple_user: NotRequired["capo_datasync.types.hdfs_user.HdfsUser"]
    """<p>The user name used to identify the client on the host operating system.</p>"""
    kerberos_principal: NotRequired[
        "capo_datasync.types.kerberos_principal.KerberosPrincipal"
    ]
    """<p>The Kerberos principal with access to the files and folders on the HDFS cluster. </p>"""
    kerberos_keytab: NotRequired[
        "capo_datasync.types.kerberos_keytab_file.KerberosKeytabFile"
    ]
    """<p>The Kerberos key table (keytab) that contains mappings between the defined Kerberos principal and the encrypted keys. You can load the keytab from a file by providing the file's address.</p>"""
    kerberos_krb5_conf: NotRequired[
        "capo_datasync.types.kerberos_krb5_conf_file.KerberosKrb5ConfFile"
    ]
    """<p>The <code>krb5.conf</code> file that contains the Kerberos configuration information. You can load the <code>krb5.conf</code> file by providing the file's address. If you're using the CLI, it performs the base64 encoding for you. Otherwise, provide the base64-encoded text.</p>"""
    agent_arns: NotRequired["capo_datasync.types.agent_arn_list.AgentArnList"]
    """<p>The Amazon Resource Names (ARNs) of the DataSync agents that can connect to your HDFS cluster.</p>"""
    cmk_secret_config: NotRequired[
        "capo_datasync.types.cmk_secret_config.CmkSecretConfig"
    ]
    """<p>Specifies configuration information for a DataSync-managed secret, such as a <code>KerberosKeytab</code> or set of credentials that DataSync uses to access a specific transfer location, and a customer-managed KMS key.</p>"""
    custom_secret_config: NotRequired[
        "capo_datasync.types.custom_secret_config.CustomSecretConfig"
    ]
    """<p>Specifies configuration information for a customer-managed secret, such as a <code>KerberosKeytab</code> or set of credentials that DataSync uses to access a specific transfer location, and a customer-managed Identity and Access Management (IAM) role that provides access to the secret.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateLocationHdfsRequest) -> dict:
    out: dict = {}
    out["LocationArn"] = value["location_arn"]
    if "subdirectory" in value:
        out["Subdirectory"] = value["subdirectory"]
    if "name_nodes" in value:
        import capo_datasync.types.hdfs_name_node_list

        out["NameNodes"] = (
            capo_datasync.types.hdfs_name_node_list._serialize_aws_json_1_1(
                value["name_nodes"]
            )
        )
    if "block_size" in value:
        out["BlockSize"] = value["block_size"]
    if "replication_factor" in value:
        out["ReplicationFactor"] = value["replication_factor"]
    if "kms_key_provider_uri" in value:
        out["KmsKeyProviderUri"] = value["kms_key_provider_uri"]
    if "qop_configuration" in value:
        import capo_datasync.types.qop_configuration

        out["QopConfiguration"] = (
            capo_datasync.types.qop_configuration._serialize_aws_json_1_1(
                value["qop_configuration"]
            )
        )
    if "authentication_type" in value:
        import capo_datasync.types.hdfs_authentication_type

        out["AuthenticationType"] = (
            capo_datasync.types.hdfs_authentication_type._serialize_aws_json_1_1(
                value["authentication_type"]
            )
        )
    if "simple_user" in value:
        out["SimpleUser"] = value["simple_user"]
    if "kerberos_principal" in value:
        out["KerberosPrincipal"] = value["kerberos_principal"]
    if "kerberos_keytab" in value:
        import capo_datasync.types.kerberos_keytab_file

        out["KerberosKeytab"] = (
            capo_datasync.types.kerberos_keytab_file._serialize_aws_json_1_1(
                value["kerberos_keytab"]
            )
        )
    if "kerberos_krb5_conf" in value:
        import capo_datasync.types.kerberos_krb5_conf_file

        out["KerberosKrb5Conf"] = (
            capo_datasync.types.kerberos_krb5_conf_file._serialize_aws_json_1_1(
                value["kerberos_krb5_conf"]
            )
        )
    if "agent_arns" in value:
        import capo_datasync.types.agent_arn_list

        out["AgentArns"] = capo_datasync.types.agent_arn_list._serialize_aws_json_1_1(
            value["agent_arns"]
        )
    if "cmk_secret_config" in value:
        import capo_datasync.types.cmk_secret_config

        out["CmkSecretConfig"] = (
            capo_datasync.types.cmk_secret_config._serialize_aws_json_1_1(
                value["cmk_secret_config"]
            )
        )
    if "custom_secret_config" in value:
        import capo_datasync.types.custom_secret_config

        out["CustomSecretConfig"] = (
            capo_datasync.types.custom_secret_config._serialize_aws_json_1_1(
                value["custom_secret_config"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateLocationHdfsRequest) -> dict:
    out: dict = {}
    out["LocationArn"] = value["location_arn"]
    if "subdirectory" in value:
        out["Subdirectory"] = value["subdirectory"]
    if "name_nodes" in value:
        import capo_datasync.types.hdfs_name_node_list

        out["NameNodes"] = capo_datasync.types.hdfs_name_node_list._serialize_cbor(
            value["name_nodes"]
        )
    if "block_size" in value:
        out["BlockSize"] = value["block_size"]
    if "replication_factor" in value:
        out["ReplicationFactor"] = value["replication_factor"]
    if "kms_key_provider_uri" in value:
        out["KmsKeyProviderUri"] = value["kms_key_provider_uri"]
    if "qop_configuration" in value:
        import capo_datasync.types.qop_configuration

        out["QopConfiguration"] = capo_datasync.types.qop_configuration._serialize_cbor(
            value["qop_configuration"]
        )
    if "authentication_type" in value:
        import capo_datasync.types.hdfs_authentication_type

        out["AuthenticationType"] = (
            capo_datasync.types.hdfs_authentication_type._serialize_cbor(
                value["authentication_type"]
            )
        )
    if "simple_user" in value:
        out["SimpleUser"] = value["simple_user"]
    if "kerberos_principal" in value:
        out["KerberosPrincipal"] = value["kerberos_principal"]
    if "kerberos_keytab" in value:
        import capo_datasync.types.kerberos_keytab_file

        out["KerberosKeytab"] = (
            capo_datasync.types.kerberos_keytab_file._serialize_cbor(
                value["kerberos_keytab"]
            )
        )
    if "kerberos_krb5_conf" in value:
        import capo_datasync.types.kerberos_krb5_conf_file

        out["KerberosKrb5Conf"] = (
            capo_datasync.types.kerberos_krb5_conf_file._serialize_cbor(
                value["kerberos_krb5_conf"]
            )
        )
    if "agent_arns" in value:
        import capo_datasync.types.agent_arn_list

        out["AgentArns"] = capo_datasync.types.agent_arn_list._serialize_cbor(
            value["agent_arns"]
        )
    if "cmk_secret_config" in value:
        import capo_datasync.types.cmk_secret_config

        out["CmkSecretConfig"] = capo_datasync.types.cmk_secret_config._serialize_cbor(
            value["cmk_secret_config"]
        )
    if "custom_secret_config" in value:
        import capo_datasync.types.custom_secret_config

        out["CustomSecretConfig"] = (
            capo_datasync.types.custom_secret_config._serialize_cbor(
                value["custom_secret_config"]
            )
        )
    return out
