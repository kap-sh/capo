"""Generated from Smithy shape ``com.amazonaws.osis#Pipeline``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_osis.types.buffer_options
    import capo_osis.types.encryption_at_rest_options
    import capo_osis.types.ingest_endpoint_urls_list
    import capo_osis.types.integer
    import capo_osis.types.log_publishing_options
    import capo_osis.types.pipeline_destination_list
    import capo_osis.types.pipeline_role_arn
    import capo_osis.types.pipeline_status
    import capo_osis.types.pipeline_status_reason
    import capo_osis.types.service_vpc_endpoints_list
    import capo_osis.types.string
    import capo_osis.types.tag_list
    import capo_osis.types.timestamp
    import capo_osis.types.vpc_endpoints_list


class Pipeline(TypedDict, closed=True):
    pipeline_name: NotRequired["capo_osis.types.string.String"]
    """<p>The name of the pipeline.</p>"""
    pipeline_arn: NotRequired["capo_osis.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the pipeline.</p>"""
    min_units: "capo_osis.types.integer.Integer"
    """<p>The minimum pipeline capacity, in Ingestion Compute Units (ICUs).</p>"""
    max_units: "capo_osis.types.integer.Integer"
    """<p>The maximum pipeline capacity, in Ingestion Compute Units (ICUs).</p>"""
    status: NotRequired["capo_osis.types.pipeline_status.PipelineStatus"]
    """<p>The current status of the pipeline.</p>"""
    status_reason: NotRequired[
        "capo_osis.types.pipeline_status_reason.PipelineStatusReason"
    ]
    """<p>The reason for the current status of the pipeline.</p>"""
    pipeline_configuration_body: NotRequired["capo_osis.types.string.String"]
    """<p>The Data Prepper pipeline configuration in YAML format.</p>"""
    created_at: NotRequired["capo_osis.types.timestamp.Timestamp"]
    """<p>The date and time when the pipeline was created.</p>"""
    last_updated_at: NotRequired["capo_osis.types.timestamp.Timestamp"]
    """<p>The date and time when the pipeline was last updated.</p>"""
    ingest_endpoint_urls: NotRequired[
        "capo_osis.types.ingest_endpoint_urls_list.IngestEndpointUrlsList"
    ]
    """<p>The ingestion endpoints for the pipeline, which you can send data to.</p>"""
    log_publishing_options: NotRequired[
        "capo_osis.types.log_publishing_options.LogPublishingOptions"
    ]
    """<p>Key-value pairs that represent log publishing settings.</p>"""
    vpc_endpoints: NotRequired["capo_osis.types.vpc_endpoints_list.VpcEndpointsList"]
    """<p>The VPC interface endpoints that have access to the pipeline.</p>"""
    buffer_options: NotRequired["capo_osis.types.buffer_options.BufferOptions"]
    encryption_at_rest_options: NotRequired[
        "capo_osis.types.encryption_at_rest_options.EncryptionAtRestOptions"
    ]
    vpc_endpoint_service: NotRequired["capo_osis.types.string.String"]
    """<p>The VPC endpoint service name for the pipeline.</p>"""
    service_vpc_endpoints: NotRequired[
        "capo_osis.types.service_vpc_endpoints_list.ServiceVpcEndpointsList"
    ]
    """<p>A list of VPC endpoints that OpenSearch Ingestion has created to other Amazon Web Services services.</p>"""
    destinations: NotRequired[
        "capo_osis.types.pipeline_destination_list.PipelineDestinationList"
    ]
    """<p>Destinations to which the pipeline writes data.</p>"""
    tags: NotRequired["capo_osis.types.tag_list.TagList"]
    """<p>A list of tags associated with the given pipeline.</p>"""
    pipeline_role_arn: NotRequired["capo_osis.types.pipeline_role_arn.PipelineRoleArn"]
    """<p>The Amazon Resource Name (ARN) of the IAM role that the pipeline uses to access AWS resources.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Pipeline:
    out: Pipeline = {}  # type: ignore[typeddict-item]
    if data.get("PipelineName") is not None:
        out["pipeline_name"] = data["PipelineName"]
    if data.get("PipelineArn") is not None:
        out["pipeline_arn"] = data["PipelineArn"]
    if data.get("MinUnits") is not None:
        out["min_units"] = data["MinUnits"]
    else:
        out["min_units"] = 0
    if data.get("MaxUnits") is not None:
        out["max_units"] = data["MaxUnits"]
    else:
        out["max_units"] = 0
    if data.get("Status") is not None:
        import capo_osis.types.pipeline_status

        out["status"] = capo_osis.types.pipeline_status._deserialize_json(
            data["Status"]
        )
    if data.get("StatusReason") is not None:
        import capo_osis.types.pipeline_status_reason

        out["status_reason"] = capo_osis.types.pipeline_status_reason._deserialize_json(
            data["StatusReason"]
        )
    if data.get("PipelineConfigurationBody") is not None:
        out["pipeline_configuration_body"] = data["PipelineConfigurationBody"]
    if data.get("CreatedAt") is not None:
        import capo_osis.types.timestamp

        out["created_at"] = capo_osis.types.timestamp._deserialize_json(
            data["CreatedAt"]
        )
    if data.get("LastUpdatedAt") is not None:
        import capo_osis.types.timestamp

        out["last_updated_at"] = capo_osis.types.timestamp._deserialize_json(
            data["LastUpdatedAt"]
        )
    if data.get("IngestEndpointUrls") is not None:
        import capo_osis.types.ingest_endpoint_urls_list

        out["ingest_endpoint_urls"] = (
            capo_osis.types.ingest_endpoint_urls_list._deserialize_json(
                data["IngestEndpointUrls"]
            )
        )
    if data.get("LogPublishingOptions") is not None:
        import capo_osis.types.log_publishing_options

        out["log_publishing_options"] = (
            capo_osis.types.log_publishing_options._deserialize_json(
                data["LogPublishingOptions"]
            )
        )
    if data.get("VpcEndpoints") is not None:
        import capo_osis.types.vpc_endpoints_list

        out["vpc_endpoints"] = capo_osis.types.vpc_endpoints_list._deserialize_json(
            data["VpcEndpoints"]
        )
    if data.get("BufferOptions") is not None:
        import capo_osis.types.buffer_options

        out["buffer_options"] = capo_osis.types.buffer_options._deserialize_json(
            data["BufferOptions"]
        )
    if data.get("EncryptionAtRestOptions") is not None:
        import capo_osis.types.encryption_at_rest_options

        out["encryption_at_rest_options"] = (
            capo_osis.types.encryption_at_rest_options._deserialize_json(
                data["EncryptionAtRestOptions"]
            )
        )
    if data.get("VpcEndpointService") is not None:
        out["vpc_endpoint_service"] = data["VpcEndpointService"]
    if data.get("ServiceVpcEndpoints") is not None:
        import capo_osis.types.service_vpc_endpoints_list

        out["service_vpc_endpoints"] = (
            capo_osis.types.service_vpc_endpoints_list._deserialize_json(
                data["ServiceVpcEndpoints"]
            )
        )
    if data.get("Destinations") is not None:
        import capo_osis.types.pipeline_destination_list

        out["destinations"] = (
            capo_osis.types.pipeline_destination_list._deserialize_json(
                data["Destinations"]
            )
        )
    if data.get("Tags") is not None:
        import capo_osis.types.tag_list

        out["tags"] = capo_osis.types.tag_list._deserialize_json(data["Tags"])
    if data.get("PipelineRoleArn") is not None:
        out["pipeline_role_arn"] = data["PipelineRoleArn"]
    return out
