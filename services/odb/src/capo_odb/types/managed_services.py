"""Generated from Smithy shape ``com.amazonaws.odb#ManagedServices``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.cross_region_s3_restore_sources_access_list
    import capo_odb.types.kms_access
    import capo_odb.types.managed_s3_backup_access
    import capo_odb.types.resource_arn
    import capo_odb.types.s3_access
    import capo_odb.types.service_network_endpoint
    import capo_odb.types.string_list
    import capo_odb.types.sts_access
    import capo_odb.types.zero_etl_access


class ManagedServices(TypedDict, closed=True):
    service_network_arn: NotRequired["capo_odb.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the service network.</p>"""
    resource_gateway_arn: NotRequired["capo_odb.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the resource gateway.</p>"""
    managed_services_ipv4_cidrs: NotRequired["capo_odb.types.string_list.StringList"]
    """<p>The IPv4 CIDR blocks for the managed services.</p>"""
    service_network_endpoint: NotRequired[
        "capo_odb.types.service_network_endpoint.ServiceNetworkEndpoint"
    ]
    """<p>The service network endpoint configuration.</p>"""
    managed_s3_backup_access: NotRequired[
        "capo_odb.types.managed_s3_backup_access.ManagedS3BackupAccess"
    ]
    """<p>The managed Amazon S3 backup access configuration.</p>"""
    zero_etl_access: NotRequired["capo_odb.types.zero_etl_access.ZeroEtlAccess"]
    """<p>The Zero-ETL access configuration.</p>"""
    s3_access: NotRequired["capo_odb.types.s3_access.S3Access"]
    """<p>The Amazon S3 access configuration.</p>"""
    sts_access: NotRequired["capo_odb.types.sts_access.StsAccess"]
    """<p>The Amazon Web Services Security Token Service (STS) access configuration.</p>"""
    kms_access: NotRequired["capo_odb.types.kms_access.KmsAccess"]
    """<p>The Amazon Web Services Key Management Service (KMS) access configuration.</p>"""
    cross_region_s3_restore_sources_access: NotRequired[
        "capo_odb.types.cross_region_s3_restore_sources_access_list.CrossRegionS3RestoreSourcesAccessList"
    ]
    """<p>The access configuration for the cross-Region Amazon S3 database restore source.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ManagedServices:
    out: ManagedServices = {}  # type: ignore[typeddict-item]
    if data.get("serviceNetworkArn") is not None:
        out["service_network_arn"] = data["serviceNetworkArn"]
    if data.get("resourceGatewayArn") is not None:
        out["resource_gateway_arn"] = data["resourceGatewayArn"]
    if data.get("managedServicesIpv4Cidrs") is not None:
        import capo_odb.types.string_list

        out["managed_services_ipv4_cidrs"] = (
            capo_odb.types.string_list._deserialize_aws_json_1_0(
                data["managedServicesIpv4Cidrs"]
            )
        )
    if data.get("serviceNetworkEndpoint") is not None:
        import capo_odb.types.service_network_endpoint

        out["service_network_endpoint"] = (
            capo_odb.types.service_network_endpoint._deserialize_aws_json_1_0(
                data["serviceNetworkEndpoint"]
            )
        )
    if data.get("managedS3BackupAccess") is not None:
        import capo_odb.types.managed_s3_backup_access

        out["managed_s3_backup_access"] = (
            capo_odb.types.managed_s3_backup_access._deserialize_aws_json_1_0(
                data["managedS3BackupAccess"]
            )
        )
    if data.get("zeroEtlAccess") is not None:
        import capo_odb.types.zero_etl_access

        out["zero_etl_access"] = (
            capo_odb.types.zero_etl_access._deserialize_aws_json_1_0(
                data["zeroEtlAccess"]
            )
        )
    if data.get("s3Access") is not None:
        import capo_odb.types.s3_access

        out["s3_access"] = capo_odb.types.s3_access._deserialize_aws_json_1_0(
            data["s3Access"]
        )
    if data.get("stsAccess") is not None:
        import capo_odb.types.sts_access

        out["sts_access"] = capo_odb.types.sts_access._deserialize_aws_json_1_0(
            data["stsAccess"]
        )
    if data.get("kmsAccess") is not None:
        import capo_odb.types.kms_access

        out["kms_access"] = capo_odb.types.kms_access._deserialize_aws_json_1_0(
            data["kmsAccess"]
        )
    if data.get("crossRegionS3RestoreSourcesAccess") is not None:
        import capo_odb.types.cross_region_s3_restore_sources_access_list

        out["cross_region_s3_restore_sources_access"] = (
            capo_odb.types.cross_region_s3_restore_sources_access_list._deserialize_aws_json_1_0(
                data["crossRegionS3RestoreSourcesAccess"]
            )
        )
    return out
