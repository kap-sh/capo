"""Generated from Smithy shape ``com.amazonaws.qbusiness#GetDataSourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.application_id
    import capo_qbusiness.types.data_source_arn
    import capo_qbusiness.types.data_source_configuration
    import capo_qbusiness.types.data_source_id
    import capo_qbusiness.types.data_source_name
    import capo_qbusiness.types.data_source_status
    import capo_qbusiness.types.data_source_vpc_configuration
    import capo_qbusiness.types.description
    import capo_qbusiness.types.document_enrichment_configuration
    import capo_qbusiness.types.error_detail
    import capo_qbusiness.types.index_id
    import capo_qbusiness.types.media_extraction_configuration
    import capo_qbusiness.types.role_arn
    import capo_qbusiness.types.string
    import capo_qbusiness.types.sync_schedule
    import capo_qbusiness.types.timestamp


class GetDataSourceResponse(TypedDict, closed=True):
    application_id: NotRequired["capo_qbusiness.types.application_id.ApplicationId"]
    """<p>The identifier of the Amazon Q Business application.</p>"""
    index_id: NotRequired["capo_qbusiness.types.index_id.IndexId"]
    """<p>The identifier of the index linked to the data source connector.</p>"""
    data_source_id: NotRequired["capo_qbusiness.types.data_source_id.DataSourceId"]
    """<p>The identifier of the data source connector.</p>"""
    data_source_arn: NotRequired["capo_qbusiness.types.data_source_arn.DataSourceArn"]
    """<p>The Amazon Resource Name (ARN) of the data source.</p>"""
    display_name: NotRequired["capo_qbusiness.types.data_source_name.DataSourceName"]
    """<p>The name for the data source connector.</p>"""
    type: NotRequired["capo_qbusiness.types.string.String"]
    """<p>The type of the data source connector. For example, <code>S3</code>.</p>"""
    configuration: NotRequired[
        "capo_qbusiness.types.data_source_configuration.DataSourceConfiguration"
    ]
    """<p>The details of how the data source connector is configured.</p>"""
    vpc_configuration: NotRequired[
        "capo_qbusiness.types.data_source_vpc_configuration.DataSourceVpcConfiguration"
    ]
    """<p>Configuration information for an Amazon VPC (Virtual Private Cloud) to connect to your data source.</p>"""
    created_at: NotRequired["capo_qbusiness.types.timestamp.Timestamp"]
    """<p>The Unix timestamp when the data source connector was created.</p>"""
    updated_at: NotRequired["capo_qbusiness.types.timestamp.Timestamp"]
    """<p>The Unix timestamp when the data source connector was last updated.</p>"""
    description: NotRequired["capo_qbusiness.types.description.Description"]
    """<p>The description for the data source connector.</p>"""
    status: NotRequired["capo_qbusiness.types.data_source_status.DataSourceStatus"]
    """<p>The current status of the data source connector. When the <code>Status</code> field value is <code>FAILED</code>, the <code>ErrorMessage</code> field contains a description of the error that caused the data source connector to fail.</p>"""
    sync_schedule: NotRequired["capo_qbusiness.types.sync_schedule.SyncSchedule"]
    """<p>The schedule for Amazon Q Business to update the index.</p>"""
    role_arn: NotRequired["capo_qbusiness.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of the role with permission to access the data source and required resources.</p>"""
    error: NotRequired["capo_qbusiness.types.error_detail.ErrorDetail"]
    """<p>When the <code>Status</code> field value is <code>FAILED</code>, the <code>ErrorMessage</code> field contains a description of the error that caused the data source connector to fail.</p>"""
    document_enrichment_configuration: NotRequired[
        "capo_qbusiness.types.document_enrichment_configuration.DocumentEnrichmentConfiguration"
    ]
    media_extraction_configuration: NotRequired[
        "capo_qbusiness.types.media_extraction_configuration.MediaExtractionConfiguration"
    ]
    """<p>The configuration for extracting information from media in documents for the data source. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDataSourceResponse:
    out: GetDataSourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    if data.get("indexId") is not None:
        out["index_id"] = data["indexId"]
    if data.get("dataSourceId") is not None:
        out["data_source_id"] = data["dataSourceId"]
    if data.get("dataSourceArn") is not None:
        out["data_source_arn"] = data["dataSourceArn"]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("configuration") is not None:
        out["configuration"] = data["configuration"]
    if data.get("vpcConfiguration") is not None:
        import capo_qbusiness.types.data_source_vpc_configuration

        out["vpc_configuration"] = (
            capo_qbusiness.types.data_source_vpc_configuration._deserialize_json(
                data["vpcConfiguration"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_qbusiness.types.timestamp

        out["created_at"] = capo_qbusiness.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_qbusiness.types.timestamp

        out["updated_at"] = capo_qbusiness.types.timestamp._deserialize_json(
            data["updatedAt"]
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("status") is not None:
        import capo_qbusiness.types.data_source_status

        out["status"] = capo_qbusiness.types.data_source_status._deserialize_json(
            data["status"]
        )
    if data.get("syncSchedule") is not None:
        out["sync_schedule"] = data["syncSchedule"]
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("error") is not None:
        import capo_qbusiness.types.error_detail

        out["error"] = capo_qbusiness.types.error_detail._deserialize_json(
            data["error"]
        )
    if data.get("documentEnrichmentConfiguration") is not None:
        import capo_qbusiness.types.document_enrichment_configuration

        out["document_enrichment_configuration"] = (
            capo_qbusiness.types.document_enrichment_configuration._deserialize_json(
                data["documentEnrichmentConfiguration"]
            )
        )
    if data.get("mediaExtractionConfiguration") is not None:
        import capo_qbusiness.types.media_extraction_configuration

        out["media_extraction_configuration"] = (
            capo_qbusiness.types.media_extraction_configuration._deserialize_json(
                data["mediaExtractionConfiguration"]
            )
        )
    return out
