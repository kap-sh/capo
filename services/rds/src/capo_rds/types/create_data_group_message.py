"""Generated from Smithy shape ``com.amazonaws.rds#CreateDataGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.boolean_optional
    import capo_rds.types.data_group_endpoint_name
    import capo_rds.types.data_group_name
    import capo_rds.types.db_cluster_identifier
    import capo_rds.types.encryption_context_map
    import capo_rds.types.kms_key_id_or_arn
    import capo_rds.types.tag_list


class CreateDataGroupMessage(TypedDict, closed=True):
    db_cluster_identifier: NotRequired[
        "capo_rds.types.db_cluster_identifier.DBClusterIdentifier"
    ]
    """<p>The identifier of the DB cluster to create the data group in.</p>"""
    data_group_name: NotRequired["capo_rds.types.data_group_name.DataGroupName"]
    """<p>The name of the data group. The name must be unique within the DB cluster.</p> <p>Constraints:</p> <ul> <li> <p>For Aurora PostgreSQL, must contain from 1 to 36 letters or numbers.</p> </li> <li> <p>First character must be a letter.</p> </li> <li> <p>The name isn't case-sensitive. Amazon RDS stores it in lowercase.</p> </li> </ul>"""
    kms_key_id: NotRequired["capo_rds.types.kms_key_id_or_arn.KmsKeyIdOrArn"]
    """<p>The Amazon Web Services KMS key identifier for the key to use to encrypt the data group. The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key.</p> <p>If you don't specify a KMS key, the data group uses the same encryption as the DB cluster.</p>"""
    additional_encryption_context: NotRequired[
        "capo_rds.types.encryption_context_map.EncryptionContextMap"
    ]
    """<p>An optional set of non-secret key-value pairs that contains additional contextual information about the data. For more information, see <a href="https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#encrypt_context">Encryption context</a> in the <i>Amazon Web Services Key Management Service Developer Guide</i>.</p> <p>You can only include this parameter if you specify the <code>KmsKeyId</code> parameter.</p>"""
    enable_endpoint: NotRequired["capo_rds.types.boolean_optional.BooleanOptional"]
    """<p>Specifies whether to create an endpoint for the data group. The data group endpoint stays the same when the data group moves to another DB cluster.</p> <p>If you enable the endpoint, you must also specify <code>DataGroupEndpointName</code>.</p>"""
    data_group_endpoint_name: NotRequired[
        "capo_rds.types.data_group_endpoint_name.DataGroupEndpointName"
    ]
    """<p>The name of the data group endpoint. The name must be unique in your Amazon Web Services account in the current Amazon Web Services Region.</p> <p>Specify this parameter only when <code>EnableEndpoint</code> is <code>true</code>.</p>"""
    tags: NotRequired["capo_rds.types.tag_list.TagList"]
    """<p>Tags to assign to the data group.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateDataGroupMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "db_cluster_identifier" in value:
        pairs.append(
            (f"{key_prefix}DBClusterIdentifier", str(value["db_cluster_identifier"]))
        )
    if "data_group_name" in value:
        pairs.append((f"{key_prefix}DataGroupName", str(value["data_group_name"])))
    if "kms_key_id" in value:
        pairs.append((f"{key_prefix}KmsKeyId", str(value["kms_key_id"])))
    if "additional_encryption_context" in value:
        import capo_rds.types.encryption_context_map

        capo_rds.types.encryption_context_map._serialize_query(
            value["additional_encryption_context"],
            pairs,
            f"{key_prefix}AdditionalEncryptionContext",
        )
    if "enable_endpoint" in value:
        pairs.append(
            (
                f"{key_prefix}EnableEndpoint",
                "true" if value["enable_endpoint"] else "false",
            )
        )
    if "data_group_endpoint_name" in value:
        pairs.append(
            (
                f"{key_prefix}DataGroupEndpointName",
                str(value["data_group_endpoint_name"]),
            )
        )
    if "tags" in value:
        import capo_rds.types.tag_list

        capo_rds.types.tag_list._serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )
