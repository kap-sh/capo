"""Generated from Smithy shape ``com.amazonaws.firehose#AmazonopensearchserviceDestinationDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_firehose.types.amazonopensearchservice_buffering_hints
    import capo_firehose.types.amazonopensearchservice_cluster_endpoint
    import capo_firehose.types.amazonopensearchservice_domain_arn
    import capo_firehose.types.amazonopensearchservice_index_name
    import capo_firehose.types.amazonopensearchservice_index_rotation_period
    import capo_firehose.types.amazonopensearchservice_retry_options
    import capo_firehose.types.amazonopensearchservice_s3_backup_mode
    import capo_firehose.types.amazonopensearchservice_type_name
    import capo_firehose.types.cloud_watch_logging_options
    import capo_firehose.types.document_id_options
    import capo_firehose.types.processing_configuration
    import capo_firehose.types.role_arn
    import capo_firehose.types.s3_destination_description
    import capo_firehose.types.vpc_configuration_description


class AmazonopensearchserviceDestinationDescription(TypedDict, closed=True):
    role_arn: NotRequired["capo_firehose.types.role_arn.RoleARN"]
    """<p>The Amazon Resource Name (ARN) of the Amazon Web Services credentials. </p>"""
    domain_arn: NotRequired[
        "capo_firehose.types.amazonopensearchservice_domain_arn.AmazonopensearchserviceDomainARN"
    ]
    """<p>The ARN of the Amazon OpenSearch Service domain.</p>"""
    cluster_endpoint: NotRequired[
        "capo_firehose.types.amazonopensearchservice_cluster_endpoint.AmazonopensearchserviceClusterEndpoint"
    ]
    """<p>The endpoint to use when communicating with the cluster. Firehose uses either this ClusterEndpoint or the DomainARN field to send data to Amazon OpenSearch Service. </p>"""
    index_name: NotRequired[
        "capo_firehose.types.amazonopensearchservice_index_name.AmazonopensearchserviceIndexName"
    ]
    """<p>The Amazon OpenSearch Service index name.</p>"""
    type_name: NotRequired[
        "capo_firehose.types.amazonopensearchservice_type_name.AmazonopensearchserviceTypeName"
    ]
    """<p>The Amazon OpenSearch Service type name. This applies to Elasticsearch 6.x and lower versions. For Elasticsearch 7.x and OpenSearch Service 1.x, there's no value for TypeName. </p>"""
    index_rotation_period: NotRequired[
        "capo_firehose.types.amazonopensearchservice_index_rotation_period.AmazonopensearchserviceIndexRotationPeriod"
    ]
    """<p>The Amazon OpenSearch Service index rotation period</p>"""
    buffering_hints: NotRequired[
        "capo_firehose.types.amazonopensearchservice_buffering_hints.AmazonopensearchserviceBufferingHints"
    ]
    """<p>The buffering options.</p>"""
    retry_options: NotRequired[
        "capo_firehose.types.amazonopensearchservice_retry_options.AmazonopensearchserviceRetryOptions"
    ]
    """<p>The Amazon OpenSearch Service retry options.</p>"""
    s3_backup_mode: NotRequired[
        "capo_firehose.types.amazonopensearchservice_s3_backup_mode.AmazonopensearchserviceS3BackupMode"
    ]
    """<p>The Amazon S3 backup mode.</p>"""
    s3_destination_description: NotRequired[
        "capo_firehose.types.s3_destination_description.S3DestinationDescription"
    ]
    processing_configuration: NotRequired[
        "capo_firehose.types.processing_configuration.ProcessingConfiguration"
    ]
    cloud_watch_logging_options: NotRequired[
        "capo_firehose.types.cloud_watch_logging_options.CloudWatchLoggingOptions"
    ]
    vpc_configuration_description: NotRequired[
        "capo_firehose.types.vpc_configuration_description.VpcConfigurationDescription"
    ]
    document_id_options: NotRequired[
        "capo_firehose.types.document_id_options.DocumentIdOptions"
    ]
    """<p>Indicates the method for setting up document ID. The supported methods are Firehose generated document ID and OpenSearch Service generated document ID.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> AmazonopensearchserviceDestinationDescription:
    out: AmazonopensearchserviceDestinationDescription = {}  # type: ignore[typeddict-item]
    if data.get("RoleARN") is not None:
        out["role_arn"] = data["RoleARN"]
    if data.get("DomainARN") is not None:
        out["domain_arn"] = data["DomainARN"]
    if data.get("ClusterEndpoint") is not None:
        out["cluster_endpoint"] = data["ClusterEndpoint"]
    if data.get("IndexName") is not None:
        out["index_name"] = data["IndexName"]
    if data.get("TypeName") is not None:
        out["type_name"] = data["TypeName"]
    if data.get("IndexRotationPeriod") is not None:
        import capo_firehose.types.amazonopensearchservice_index_rotation_period

        out["index_rotation_period"] = (
            capo_firehose.types.amazonopensearchservice_index_rotation_period._deserialize_aws_json_1_1(
                data["IndexRotationPeriod"]
            )
        )
    if data.get("BufferingHints") is not None:
        import capo_firehose.types.amazonopensearchservice_buffering_hints

        out["buffering_hints"] = (
            capo_firehose.types.amazonopensearchservice_buffering_hints._deserialize_aws_json_1_1(
                data["BufferingHints"]
            )
        )
    if data.get("RetryOptions") is not None:
        import capo_firehose.types.amazonopensearchservice_retry_options

        out["retry_options"] = (
            capo_firehose.types.amazonopensearchservice_retry_options._deserialize_aws_json_1_1(
                data["RetryOptions"]
            )
        )
    if data.get("S3BackupMode") is not None:
        import capo_firehose.types.amazonopensearchservice_s3_backup_mode

        out["s3_backup_mode"] = (
            capo_firehose.types.amazonopensearchservice_s3_backup_mode._deserialize_aws_json_1_1(
                data["S3BackupMode"]
            )
        )
    if data.get("S3DestinationDescription") is not None:
        import capo_firehose.types.s3_destination_description

        out["s3_destination_description"] = (
            capo_firehose.types.s3_destination_description._deserialize_aws_json_1_1(
                data["S3DestinationDescription"]
            )
        )
    if data.get("ProcessingConfiguration") is not None:
        import capo_firehose.types.processing_configuration

        out["processing_configuration"] = (
            capo_firehose.types.processing_configuration._deserialize_aws_json_1_1(
                data["ProcessingConfiguration"]
            )
        )
    if data.get("CloudWatchLoggingOptions") is not None:
        import capo_firehose.types.cloud_watch_logging_options

        out["cloud_watch_logging_options"] = (
            capo_firehose.types.cloud_watch_logging_options._deserialize_aws_json_1_1(
                data["CloudWatchLoggingOptions"]
            )
        )
    if data.get("VpcConfigurationDescription") is not None:
        import capo_firehose.types.vpc_configuration_description

        out["vpc_configuration_description"] = (
            capo_firehose.types.vpc_configuration_description._deserialize_aws_json_1_1(
                data["VpcConfigurationDescription"]
            )
        )
    if data.get("DocumentIdOptions") is not None:
        import capo_firehose.types.document_id_options

        out["document_id_options"] = (
            capo_firehose.types.document_id_options._deserialize_aws_json_1_1(
                data["DocumentIdOptions"]
            )
        )
    return out
