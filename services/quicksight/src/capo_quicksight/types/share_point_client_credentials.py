"""Generated from Smithy shape ``com.amazonaws.quicksight#SharePointClientCredentials``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.data_source_cert_thumbprint
    import capo_quicksight.types.data_source_kms_key_arn


class SharePointClientCredentials(TypedDict, closed=True):
    kms_key_arn: "capo_quicksight.types.data_source_kms_key_arn.DataSourceKmsKeyArn"
    """<p>The Amazon Resource Name (ARN) of the Key Management Service (KMS) key used to encrypt the SharePoint certificate credentials. This field is required.</p>"""
    cert_thumbprint: (
        "capo_quicksight.types.data_source_cert_thumbprint.DataSourceCertThumbprint"
    )
    """<p>The thumbprint of the certificate used for two-legged OAuth (2LO) authentication to SharePoint. This field is required.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SharePointClientCredentials) -> dict:
    out: dict = {}
    out["KmsKeyArn"] = value["kms_key_arn"]
    out["CertThumbprint"] = value["cert_thumbprint"]
    return out


def _redact_sensitive(value: SharePointClientCredentials) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "kms_key_arn" in value:
        out["kms_key_arn"] = "*** Sensitive Data Redacted ***"
    if "cert_thumbprint" in value:
        out["cert_thumbprint"] = "*** Sensitive Data Redacted ***"
    return out
