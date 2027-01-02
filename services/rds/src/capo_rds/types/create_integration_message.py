"""Generated from Smithy shape ``com.amazonaws.rds#CreateIntegrationMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.arn
    import capo_rds.types.data_filter
    import capo_rds.types.data_rules
    import capo_rds.types.encryption_context_map
    import capo_rds.types.integration_description
    import capo_rds.types.integration_name
    import capo_rds.types.source_arn
    import capo_rds.types.string
    import capo_rds.types.tag_list


class CreateIntegrationMessage(TypedDict, closed=True):
    source_arn: NotRequired["capo_rds.types.source_arn.SourceArn"]
    """<p>The Amazon Resource Name (ARN) of the database to use as the source for replication.</p>"""
    target_arn: NotRequired["capo_rds.types.arn.Arn"]
    """<p>The ARN of the Redshift data warehouse to use as the target for replication.</p>"""
    integration_name: NotRequired["capo_rds.types.integration_name.IntegrationName"]
    """<p>The name of the integration.</p>"""
    kms_key_id: NotRequired["capo_rds.types.string.String"]
    """<p>The Amazon Web Services Key Management System (Amazon Web Services KMS) key identifier for the key to use to encrypt the integration. If you don't specify an encryption key, RDS uses a default Amazon Web Services owned key. </p>"""
    additional_encryption_context: NotRequired[
        "capo_rds.types.encryption_context_map.EncryptionContextMap"
    ]
    """<p>An optional set of non-secret key–value pairs that contains additional contextual information about the data. For more information, see <a href="https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#encrypt_context">Encryption context</a> in the <i>Amazon Web Services Key Management Service Developer Guide</i>.</p> <p>You can only include this parameter if you specify the <code>KMSKeyId</code> parameter.</p>"""
    tags: NotRequired["capo_rds.types.tag_list.TagList"]
    data_filter: NotRequired["capo_rds.types.data_filter.DataFilter"]
    """<p>Data filtering options for the integration. For more information, see <a href="https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/zero-etl.filtering.html">Data filtering for Aurora zero-ETL integrations with Amazon Redshift</a> or <a href="https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/zero-etl.filtering.html">Data filtering for Amazon RDS zero-ETL integrations with Amazon Redshift</a>. </p>"""
    description: NotRequired[
        "capo_rds.types.integration_description.IntegrationDescription"
    ]
    """<p>A description of the integration.</p>"""
    data_rules: NotRequired["capo_rds.types.data_rules.DataRules"]
    """<p>Data rules for the integration, provided as a JSON string. Data rules define how data is processed for the integration.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateIntegrationMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "source_arn" in value:
        pairs.append((f"{key_prefix}SourceArn", str(value["source_arn"])))
    if "target_arn" in value:
        pairs.append((f"{key_prefix}TargetArn", str(value["target_arn"])))
    if "integration_name" in value:
        pairs.append((f"{key_prefix}IntegrationName", str(value["integration_name"])))
    if "kms_key_id" in value:
        pairs.append((f"{key_prefix}KMSKeyId", str(value["kms_key_id"])))
    if "additional_encryption_context" in value:
        import capo_rds.types.encryption_context_map

        capo_rds.types.encryption_context_map._serialize_query(
            value["additional_encryption_context"],
            pairs,
            f"{key_prefix}AdditionalEncryptionContext",
        )
    if "tags" in value:
        import capo_rds.types.tag_list

        capo_rds.types.tag_list._serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )
    if "data_filter" in value:
        pairs.append((f"{key_prefix}DataFilter", str(value["data_filter"])))
    if "description" in value:
        pairs.append((f"{key_prefix}Description", str(value["description"])))
    if "data_rules" in value:
        pairs.append((f"{key_prefix}DataRules", str(value["data_rules"])))
