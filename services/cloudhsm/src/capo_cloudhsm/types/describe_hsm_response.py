"""Generated from Smithy shape ``com.amazonaws.cloudhsm#DescribeHsmResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudhsm.types.az
    import capo_cloudhsm.types.eni_id
    import capo_cloudhsm.types.hsm_arn
    import capo_cloudhsm.types.hsm_serial_number
    import capo_cloudhsm.types.hsm_status
    import capo_cloudhsm.types.iam_role_arn
    import capo_cloudhsm.types.ip_address
    import capo_cloudhsm.types.partition_list
    import capo_cloudhsm.types.ssh_key
    import capo_cloudhsm.types.string
    import capo_cloudhsm.types.subnet_id
    import capo_cloudhsm.types.subscription_type
    import capo_cloudhsm.types.timestamp
    import capo_cloudhsm.types.vpc_id


class DescribeHsmResponse(TypedDict, closed=True):
    hsm_arn: NotRequired["capo_cloudhsm.types.hsm_arn.HsmArn"]
    """<p>The ARN of the HSM.</p>"""
    status: NotRequired["capo_cloudhsm.types.hsm_status.HsmStatus"]
    """<p>The status of the HSM.</p>"""
    status_details: NotRequired["capo_cloudhsm.types.string.String"]
    """<p>Contains additional information about the status of the HSM.</p>"""
    availability_zone: NotRequired["capo_cloudhsm.types.az.AZ"]
    """<p>The Availability Zone that the HSM is in.</p>"""
    eni_id: NotRequired["capo_cloudhsm.types.eni_id.EniId"]
    """<p>The identifier of the elastic network interface (ENI) attached to the HSM.</p>"""
    eni_ip: NotRequired["capo_cloudhsm.types.ip_address.IpAddress"]
    """<p>The IP address assigned to the HSM's ENI.</p>"""
    subscription_type: NotRequired[
        "capo_cloudhsm.types.subscription_type.SubscriptionType"
    ]
    subscription_start_date: NotRequired["capo_cloudhsm.types.timestamp.Timestamp"]
    """<p>The subscription start date.</p>"""
    subscription_end_date: NotRequired["capo_cloudhsm.types.timestamp.Timestamp"]
    """<p>The subscription end date.</p>"""
    vpc_id: NotRequired["capo_cloudhsm.types.vpc_id.VpcId"]
    """<p>The identifier of the VPC that the HSM is in.</p>"""
    subnet_id: NotRequired["capo_cloudhsm.types.subnet_id.SubnetId"]
    """<p>The identifier of the subnet that the HSM is in.</p>"""
    iam_role_arn: NotRequired["capo_cloudhsm.types.iam_role_arn.IamRoleArn"]
    """<p>The ARN of the IAM role assigned to the HSM.</p>"""
    serial_number: NotRequired["capo_cloudhsm.types.hsm_serial_number.HsmSerialNumber"]
    """<p>The serial number of the HSM.</p>"""
    vendor_name: NotRequired["capo_cloudhsm.types.string.String"]
    """<p>The name of the HSM vendor.</p>"""
    hsm_type: NotRequired["capo_cloudhsm.types.string.String"]
    """<p>The HSM model type.</p>"""
    software_version: NotRequired["capo_cloudhsm.types.string.String"]
    """<p>The HSM software version.</p>"""
    ssh_public_key: NotRequired["capo_cloudhsm.types.ssh_key.SshKey"]
    """<p>The public SSH key.</p>"""
    ssh_key_last_updated: NotRequired["capo_cloudhsm.types.timestamp.Timestamp"]
    """<p>The date and time that the SSH key was last updated.</p>"""
    server_cert_uri: NotRequired["capo_cloudhsm.types.string.String"]
    """<p>The URI of the certificate server.</p>"""
    server_cert_last_updated: NotRequired["capo_cloudhsm.types.timestamp.Timestamp"]
    """<p>The date and time that the server certificate was last updated.</p>"""
    partitions: NotRequired["capo_cloudhsm.types.partition_list.PartitionList"]
    """<p>The list of partitions on the HSM.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeHsmResponse:
    out: DescribeHsmResponse = {}  # type: ignore[typeddict-item]
    if data.get("HsmArn") is not None:
        out["hsm_arn"] = data["HsmArn"]
    if data.get("Status") is not None:
        import capo_cloudhsm.types.hsm_status

        out["status"] = capo_cloudhsm.types.hsm_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("StatusDetails") is not None:
        out["status_details"] = data["StatusDetails"]
    if data.get("AvailabilityZone") is not None:
        out["availability_zone"] = data["AvailabilityZone"]
    if data.get("EniId") is not None:
        out["eni_id"] = data["EniId"]
    if data.get("EniIp") is not None:
        out["eni_ip"] = data["EniIp"]
    if data.get("SubscriptionType") is not None:
        import capo_cloudhsm.types.subscription_type

        out["subscription_type"] = (
            capo_cloudhsm.types.subscription_type._deserialize_aws_json_1_1(
                data["SubscriptionType"]
            )
        )
    if data.get("SubscriptionStartDate") is not None:
        out["subscription_start_date"] = data["SubscriptionStartDate"]
    if data.get("SubscriptionEndDate") is not None:
        out["subscription_end_date"] = data["SubscriptionEndDate"]
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    if data.get("SubnetId") is not None:
        out["subnet_id"] = data["SubnetId"]
    if data.get("IamRoleArn") is not None:
        out["iam_role_arn"] = data["IamRoleArn"]
    if data.get("SerialNumber") is not None:
        out["serial_number"] = data["SerialNumber"]
    if data.get("VendorName") is not None:
        out["vendor_name"] = data["VendorName"]
    if data.get("HsmType") is not None:
        out["hsm_type"] = data["HsmType"]
    if data.get("SoftwareVersion") is not None:
        out["software_version"] = data["SoftwareVersion"]
    if data.get("SshPublicKey") is not None:
        out["ssh_public_key"] = data["SshPublicKey"]
    if data.get("SshKeyLastUpdated") is not None:
        out["ssh_key_last_updated"] = data["SshKeyLastUpdated"]
    if data.get("ServerCertUri") is not None:
        out["server_cert_uri"] = data["ServerCertUri"]
    if data.get("ServerCertLastUpdated") is not None:
        out["server_cert_last_updated"] = data["ServerCertLastUpdated"]
    if data.get("Partitions") is not None:
        import capo_cloudhsm.types.partition_list

        out["partitions"] = (
            capo_cloudhsm.types.partition_list._deserialize_aws_json_1_1(
                data["Partitions"]
            )
        )
    return out
