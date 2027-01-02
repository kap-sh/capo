"""Generated from Smithy shape ``com.amazonaws.redshift#Integration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.description
    import capo_redshift.types.encryption_context_map
    import capo_redshift.types.integration_arn
    import capo_redshift.types.integration_error_list
    import capo_redshift.types.integration_name
    import capo_redshift.types.source_arn
    import capo_redshift.types.string
    import capo_redshift.types.t_stamp
    import capo_redshift.types.tag_list
    import capo_redshift.types.target_arn
    import capo_redshift.types.zero_etl_integration_status


class Integration(TypedDict, closed=True):
    integration_arn: NotRequired["capo_redshift.types.integration_arn.IntegrationArn"]
    """<p>The Amazon Resource Name (ARN) of the integration.</p>"""
    integration_name: NotRequired[
        "capo_redshift.types.integration_name.IntegrationName"
    ]
    """<p>The name of the integration.</p>"""
    source_arn: NotRequired["capo_redshift.types.source_arn.SourceArn"]
    """<p>The Amazon Resource Name (ARN) of the database used as the source for replication.</p>"""
    target_arn: NotRequired["capo_redshift.types.target_arn.TargetArn"]
    """<p>The Amazon Resource Name (ARN) of the Amazon Redshift data warehouse to use as the target for replication.</p>"""
    status: NotRequired[
        "capo_redshift.types.zero_etl_integration_status.ZeroETLIntegrationStatus"
    ]
    """<p>The current status of the integration.</p>"""
    errors: NotRequired[
        "capo_redshift.types.integration_error_list.IntegrationErrorList"
    ]
    """<p>Any errors associated with the integration.</p>"""
    create_time: NotRequired["capo_redshift.types.t_stamp.TStamp"]
    """<p>The time (UTC) when the integration was created.</p>"""
    description: NotRequired["capo_redshift.types.description.Description"]
    """<p>The description of the integration.</p>"""
    kms_key_id: NotRequired["capo_redshift.types.string.String"]
    """<p>The Key Management Service (KMS) key identifier for the key used to encrypt the integration.</p>"""
    additional_encryption_context: NotRequired[
        "capo_redshift.types.encryption_context_map.EncryptionContextMap"
    ]
    """<p>The encryption context for the integration. For more information, see <a href="https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#encrypt_context">Encryption context</a> in the <i>Amazon Web Services Key Management Service Developer Guide</i>.</p>"""
    tags: NotRequired["capo_redshift.types.tag_list.TagList"]
    """<p>The list of tags associated with the integration.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> Integration:
    out: Integration = {}  # type: ignore[typeddict-item]
    child_integration_arn = el.find("IntegrationArn")
    if child_integration_arn is not None:
        out["integration_arn"] = str(child_integration_arn.text or "")
    child_integration_name = el.find("IntegrationName")
    if child_integration_name is not None:
        out["integration_name"] = str(child_integration_name.text or "")
    child_source_arn = el.find("SourceArn")
    if child_source_arn is not None:
        out["source_arn"] = str(child_source_arn.text or "")
    child_target_arn = el.find("TargetArn")
    if child_target_arn is not None:
        out["target_arn"] = str(child_target_arn.text or "")
    child_status = el.find("Status")
    if child_status is not None:
        import capo_redshift.types.zero_etl_integration_status

        out["status"] = (
            capo_redshift.types.zero_etl_integration_status._deserialize_query(
                child_status
            )
        )
    child_errors = el.find("Errors")
    if child_errors is not None:
        import capo_redshift.types.integration_error_list

        out["errors"] = capo_redshift.types.integration_error_list._deserialize_query(
            child_errors
        )
    child_create_time = el.find("CreateTime")
    if child_create_time is not None:
        import capo_redshift.types.t_stamp

        out["create_time"] = capo_redshift.types.t_stamp._deserialize_query(
            child_create_time
        )
    child_description = el.find("Description")
    if child_description is not None:
        out["description"] = str(child_description.text or "")
    child_kms_key_id = el.find("KMSKeyId")
    if child_kms_key_id is not None:
        out["kms_key_id"] = str(child_kms_key_id.text or "")
    child_additional_encryption_context = el.find("AdditionalEncryptionContext")
    if child_additional_encryption_context is not None:
        import capo_redshift.types.encryption_context_map

        out["additional_encryption_context"] = (
            capo_redshift.types.encryption_context_map._deserialize_query(
                child_additional_encryption_context
            )
        )
    child_tags = el.find("Tags")
    if child_tags is not None:
        import capo_redshift.types.tag_list

        out["tags"] = capo_redshift.types.tag_list._deserialize_query(child_tags)
    return out
