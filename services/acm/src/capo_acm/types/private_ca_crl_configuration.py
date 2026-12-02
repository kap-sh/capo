"""Generated from Smithy shape ``com.amazonaws.acm#PrivateCaCrlConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.private_ca_boolean
    import capo_acm.types.private_ca_crl_distribution_point_extension_configuration
    import capo_acm.types.private_ca_crl_type
    import capo_acm.types.private_ca_s3_object_acl


class PrivateCaCrlConfiguration(TypedDict, closed=True):
    enabled: "capo_acm.types.private_ca_boolean.PrivateCaBoolean"
    """Whether the certificate authority publishes a CRL."""
    expiration_in_days: NotRequired["int"]
    """How many days a published CRL is valid, 1 to 5,000."""
    custom_cname: NotRequired["str"]
    """A DNS name that certificates name as the CRL distribution point in place of the Amazon S3 bucket's name."""
    s3_object_acl: NotRequired[
        "capo_acm.types.private_ca_s3_object_acl.PrivateCaS3ObjectAcl"
    ]
    """Who can read the CRL object in the Amazon S3 bucket."""
    crl_distribution_point_extension_configuration: NotRequired[
        "capo_acm.types.private_ca_crl_distribution_point_extension_configuration.PrivateCaCrlDistributionPointExtensionConfiguration"
    ]
    """Whether certificates the certificate authority issues name the CRL distribution point."""
    crl_type: NotRequired["capo_acm.types.private_ca_crl_type.PrivateCaCrlType"]
    """Whether the certificate authority publishes one complete CRL or partitioned CRLs."""
    custom_path: NotRequired["str"]
    """The path of the CRL in the Amazon S3 bucket."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PrivateCaCrlConfiguration) -> dict:
    out: dict = {}
    out["Enabled"] = value["enabled"]
    if "expiration_in_days" in value:
        out["ExpirationInDays"] = value["expiration_in_days"]
    if "custom_cname" in value:
        out["CustomCname"] = value["custom_cname"]
    if "s3_object_acl" in value:
        import capo_acm.types.private_ca_s3_object_acl

        out["S3ObjectAcl"] = (
            capo_acm.types.private_ca_s3_object_acl.serialize_aws_json_1_1(
                value["s3_object_acl"]
            )
        )
    if "crl_distribution_point_extension_configuration" in value:
        import capo_acm.types.private_ca_crl_distribution_point_extension_configuration

        out["CrlDistributionPointExtensionConfiguration"] = (
            capo_acm.types.private_ca_crl_distribution_point_extension_configuration.serialize_aws_json_1_1(
                value["crl_distribution_point_extension_configuration"]
            )
        )
    if "crl_type" in value:
        import capo_acm.types.private_ca_crl_type

        out["CrlType"] = capo_acm.types.private_ca_crl_type.serialize_aws_json_1_1(
            value["crl_type"]
        )
    if "custom_path" in value:
        out["CustomPath"] = value["custom_path"]
    return out


def deserialize_aws_json_1_1(data: dict) -> PrivateCaCrlConfiguration:
    out: PrivateCaCrlConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    else:
        out["enabled"] = False
    if data.get("ExpirationInDays") is not None:
        out["expiration_in_days"] = data["ExpirationInDays"]
    if data.get("CustomCname") is not None:
        out["custom_cname"] = data["CustomCname"]
    if data.get("S3ObjectAcl") is not None:
        import capo_acm.types.private_ca_s3_object_acl

        out["s3_object_acl"] = (
            capo_acm.types.private_ca_s3_object_acl.deserialize_aws_json_1_1(
                data["S3ObjectAcl"]
            )
        )
    if data.get("CrlDistributionPointExtensionConfiguration") is not None:
        import capo_acm.types.private_ca_crl_distribution_point_extension_configuration

        out["crl_distribution_point_extension_configuration"] = (
            capo_acm.types.private_ca_crl_distribution_point_extension_configuration.deserialize_aws_json_1_1(
                data["CrlDistributionPointExtensionConfiguration"]
            )
        )
    if data.get("CrlType") is not None:
        import capo_acm.types.private_ca_crl_type

        out["crl_type"] = capo_acm.types.private_ca_crl_type.deserialize_aws_json_1_1(
            data["CrlType"]
        )
    if data.get("CustomPath") is not None:
        out["custom_path"] = data["CustomPath"]
    return out
