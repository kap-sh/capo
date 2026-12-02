"""Generated from Smithy shape ``com.amazonaws.backupexternal#CreateApplianceOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_backup_external.types.appliance_arn
    import capo_backup_external.types.sensitive_string


class CreateApplianceOutput(TypedDict, closed=True):
    appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn"
    """The Amazon Resource Name (ARN) of the appliance."""
    created_at: "datetime.datetime"
    """The date and time that the appliance was created."""
    image: NotRequired["capo_backup_external.types.sensitive_string.SensitiveString"]
    """The appliance image to deploy: the Amazon Machine Image (AMI) ID for an `EC2` appliance, or the URL to download the Open Virtual Appliance (OVA) image for a `VMWARE` appliance."""
    aws_ova_image_root_certificate_download_url: NotRequired[
        "capo_backup_external.types.sensitive_string.SensitiveString"
    ]
    """The URL to download the root certificate for the appliance's Open Virtual Appliance (OVA) image."""
    activation_token: "capo_backup_external.types.sensitive_string.SensitiveString"
    """The token used to activate the appliance."""
    activation_token_expires_at: "datetime.datetime"
    """The date and time that the activation token expires."""


# --- restJson1 ser/de ---
def serialize_json(value: CreateApplianceOutput) -> dict:
    out: dict = {}
    out["ApplianceArn"] = value["appliance_arn"]
    import capo_backup_external.types._prelude.timestamp

    out["CreatedAt"] = capo_backup_external.types._prelude.timestamp.serialize_json(
        value["created_at"]
    )
    if "image" in value:
        out["Image"] = value["image"]
    if "aws_ova_image_root_certificate_download_url" in value:
        out["AwsOvaImageRootCertificateDownloadUrl"] = value[
            "aws_ova_image_root_certificate_download_url"
        ]
    out["ActivationToken"] = value["activation_token"]
    import capo_backup_external.types._prelude.timestamp

    out["ActivationTokenExpiresAt"] = (
        capo_backup_external.types._prelude.timestamp.serialize_json(
            value["activation_token_expires_at"]
        )
    )
    return out


def deserialize_json(data: dict) -> CreateApplianceOutput:
    out: CreateApplianceOutput = {}  # type: ignore[typeddict-item]
    if data.get("ApplianceArn") is not None:
        out["appliance_arn"] = data["ApplianceArn"]
    else:
        out["appliance_arn"] = ""
    if data.get("CreatedAt") is not None:
        import capo_backup_external.types._prelude.timestamp

        out["created_at"] = (
            capo_backup_external.types._prelude.timestamp.deserialize_json(
                data["CreatedAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("Image") is not None:
        out["image"] = data["Image"]
    if data.get("AwsOvaImageRootCertificateDownloadUrl") is not None:
        out["aws_ova_image_root_certificate_download_url"] = data[
            "AwsOvaImageRootCertificateDownloadUrl"
        ]
    if data.get("ActivationToken") is not None:
        out["activation_token"] = data["ActivationToken"]
    else:
        out["activation_token"] = ""
    if data.get("ActivationTokenExpiresAt") is not None:
        import capo_backup_external.types._prelude.timestamp

        out["activation_token_expires_at"] = (
            capo_backup_external.types._prelude.timestamp.deserialize_json(
                data["ActivationTokenExpiresAt"]
            )
        )
    else:
        import datetime

        out["activation_token_expires_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out


def redact_sensitive(value: CreateApplianceOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "image" in value:
        out["image"] = "*** Sensitive Data Redacted ***"
    if "aws_ova_image_root_certificate_download_url" in value:
        out["aws_ova_image_root_certificate_download_url"] = (
            "*** Sensitive Data Redacted ***"
        )
    if "activation_token" in value:
        out["activation_token"] = "*** Sensitive Data Redacted ***"
    return out
