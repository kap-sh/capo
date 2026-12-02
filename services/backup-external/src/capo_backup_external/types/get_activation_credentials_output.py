"""Generated from Smithy shape ``com.amazonaws.backupexternal#GetActivationCredentialsOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_backup_external.types.sensitive_string


class GetActivationCredentialsOutput(TypedDict, closed=True):
    image: NotRequired["capo_backup_external.types.sensitive_string.SensitiveString"]
    """The appliance image to deploy: the Amazon Machine Image (AMI) ID for an `EC2` appliance, or the URL to download the Open Virtual Appliance (OVA) image for a `VMWARE` appliance."""
    aws_ova_image_root_certificate_download_url: NotRequired[
        "capo_backup_external.types.sensitive_string.SensitiveString"
    ]
    """The URL to download the root certificate for the appliance's Open Virtual Appliance (OVA) image."""
    activation_token_expires_at: "datetime.datetime"
    """The date and time that the activation token expires."""
    activation_token: "capo_backup_external.types.sensitive_string.SensitiveString"
    """The token used to activate the appliance."""


# --- restJson1 ser/de ---
def serialize_json(value: GetActivationCredentialsOutput) -> dict:
    out: dict = {}
    if "image" in value:
        out["Image"] = value["image"]
    if "aws_ova_image_root_certificate_download_url" in value:
        out["AwsOvaImageRootCertificateDownloadUrl"] = value[
            "aws_ova_image_root_certificate_download_url"
        ]
    import capo_backup_external.types._prelude.timestamp

    out["ActivationTokenExpiresAt"] = (
        capo_backup_external.types._prelude.timestamp.serialize_json(
            value["activation_token_expires_at"]
        )
    )
    out["ActivationToken"] = value["activation_token"]
    return out


def deserialize_json(data: dict) -> GetActivationCredentialsOutput:
    out: GetActivationCredentialsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Image") is not None:
        out["image"] = data["Image"]
    if data.get("AwsOvaImageRootCertificateDownloadUrl") is not None:
        out["aws_ova_image_root_certificate_download_url"] = data[
            "AwsOvaImageRootCertificateDownloadUrl"
        ]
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
    if data.get("ActivationToken") is not None:
        out["activation_token"] = data["ActivationToken"]
    else:
        out["activation_token"] = ""
    return out


def redact_sensitive(value: GetActivationCredentialsOutput) -> dict[str, Any]:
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
