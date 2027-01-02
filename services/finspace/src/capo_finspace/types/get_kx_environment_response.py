"""Generated from Smithy shape ``com.amazonaws.finspace#GetKxEnvironmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.availability_zone_ids
    import capo_finspace.types.custom_dns_configuration
    import capo_finspace.types.description
    import capo_finspace.types.dns_status
    import capo_finspace.types.environment_arn
    import capo_finspace.types.environment_error_message
    import capo_finspace.types.environment_status
    import capo_finspace.types.id_type
    import capo_finspace.types.kms_key_id
    import capo_finspace.types.kx_environment_name
    import capo_finspace.types.string_value_length1to255
    import capo_finspace.types.tgw_status
    import capo_finspace.types.timestamp
    import capo_finspace.types.transit_gateway_configuration


class GetKxEnvironmentResponse(TypedDict, closed=True):
    name: NotRequired["capo_finspace.types.kx_environment_name.KxEnvironmentName"]
    """<p>The name of the kdb environment.</p>"""
    environment_id: NotRequired["capo_finspace.types.id_type.IdType"]
    """<p>A unique identifier for the kdb environment.</p>"""
    aws_account_id: NotRequired["capo_finspace.types.id_type.IdType"]
    """<p>The unique identifier of the AWS account that is used to create the kdb environment.</p>"""
    status: NotRequired["capo_finspace.types.environment_status.EnvironmentStatus"]
    """<p>The status of the kdb environment.</p>"""
    tgw_status: NotRequired["capo_finspace.types.tgw_status.tgwStatus"]
    """<p>The status of the network configuration.</p>"""
    dns_status: NotRequired["capo_finspace.types.dns_status.dnsStatus"]
    """<p>The status of DNS configuration.</p>"""
    error_message: NotRequired[
        "capo_finspace.types.environment_error_message.EnvironmentErrorMessage"
    ]
    """<p>Specifies the error message that appears if a flow fails.</p>"""
    description: NotRequired["capo_finspace.types.description.Description"]
    """<p>A description for the kdb environment.</p>"""
    environment_arn: NotRequired["capo_finspace.types.environment_arn.EnvironmentArn"]
    """<p>The ARN identifier of the environment.</p>"""
    kms_key_id: NotRequired["capo_finspace.types.kms_key_id.KmsKeyId"]
    """<p>The KMS key ID to encrypt your data in the FinSpace environment.</p>"""
    dedicated_service_account_id: NotRequired["capo_finspace.types.id_type.IdType"]
    """<p>A unique identifier for the AWS environment infrastructure account.</p>"""
    transit_gateway_configuration: NotRequired[
        "capo_finspace.types.transit_gateway_configuration.TransitGatewayConfiguration"
    ]
    custom_dns_configuration: NotRequired[
        "capo_finspace.types.custom_dns_configuration.CustomDNSConfiguration"
    ]
    """<p>A list of DNS server name and server IP. This is used to set up Route-53 outbound resolvers.</p>"""
    creation_timestamp: NotRequired["capo_finspace.types.timestamp.Timestamp"]
    """<p>The timestamp at which the kdb environment was created in FinSpace. </p>"""
    update_timestamp: NotRequired["capo_finspace.types.timestamp.Timestamp"]
    """<p>The timestamp at which the kdb environment was updated. </p>"""
    availability_zone_ids: NotRequired[
        "capo_finspace.types.availability_zone_ids.AvailabilityZoneIds"
    ]
    """<p>The identifier of the availability zones where subnets for the environment are created.</p>"""
    certificate_authority_arn: NotRequired[
        "capo_finspace.types.string_value_length1to255.stringValueLength1to255"
    ]
    """<p>The Amazon Resource Name (ARN) of the certificate authority of the kdb environment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetKxEnvironmentResponse:
    out: GetKxEnvironmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("environmentId") is not None:
        out["environment_id"] = data["environmentId"]
    if data.get("awsAccountId") is not None:
        out["aws_account_id"] = data["awsAccountId"]
    if data.get("status") is not None:
        import capo_finspace.types.environment_status

        out["status"] = capo_finspace.types.environment_status._deserialize_json(
            data["status"]
        )
    if data.get("tgwStatus") is not None:
        import capo_finspace.types.tgw_status

        out["tgw_status"] = capo_finspace.types.tgw_status._deserialize_json(
            data["tgwStatus"]
        )
    if data.get("dnsStatus") is not None:
        import capo_finspace.types.dns_status

        out["dns_status"] = capo_finspace.types.dns_status._deserialize_json(
            data["dnsStatus"]
        )
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    if data.get("kmsKeyId") is not None:
        out["kms_key_id"] = data["kmsKeyId"]
    if data.get("dedicatedServiceAccountId") is not None:
        out["dedicated_service_account_id"] = data["dedicatedServiceAccountId"]
    if data.get("transitGatewayConfiguration") is not None:
        import capo_finspace.types.transit_gateway_configuration

        out["transit_gateway_configuration"] = (
            capo_finspace.types.transit_gateway_configuration._deserialize_json(
                data["transitGatewayConfiguration"]
            )
        )
    if data.get("customDNSConfiguration") is not None:
        import capo_finspace.types.custom_dns_configuration

        out["custom_dns_configuration"] = (
            capo_finspace.types.custom_dns_configuration._deserialize_json(
                data["customDNSConfiguration"]
            )
        )
    if data.get("creationTimestamp") is not None:
        import capo_finspace.types.timestamp

        out["creation_timestamp"] = capo_finspace.types.timestamp._deserialize_json(
            data["creationTimestamp"]
        )
    if data.get("updateTimestamp") is not None:
        import capo_finspace.types.timestamp

        out["update_timestamp"] = capo_finspace.types.timestamp._deserialize_json(
            data["updateTimestamp"]
        )
    if data.get("availabilityZoneIds") is not None:
        import capo_finspace.types.availability_zone_ids

        out["availability_zone_ids"] = (
            capo_finspace.types.availability_zone_ids._deserialize_json(
                data["availabilityZoneIds"]
            )
        )
    if data.get("certificateAuthorityArn") is not None:
        out["certificate_authority_arn"] = data["certificateAuthorityArn"]
    return out
