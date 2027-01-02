"""Generated from Smithy shape ``com.amazonaws.odb#OkvEncryptionKeyConfiguration``."""

from typing_extensions import NotRequired, TypedDict


class OkvEncryptionKeyConfiguration(TypedDict, closed=True):
    certificate_directory_name: "str"
    """<p>The name of the directory that contains the Oracle Key Vault (OKV) certificate.</p>"""
    certificate_id: NotRequired["str"]
    """<p>The identifier of the Oracle Key Vault (OKV) certificate.</p>"""
    directory_name: "str"
    """<p>The name of the directory where the Oracle Key Vault (OKV) configuration is stored.</p>"""
    okv_kms_key: "str"
    """<p>The identifier of the Oracle Key Vault (OKV) key to use for encryption.</p>"""
    okv_uri: "str"
    """<p>The URI of the Oracle Key Vault (OKV) server.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> OkvEncryptionKeyConfiguration:
    out: OkvEncryptionKeyConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("certificateDirectoryName") is not None:
        out["certificate_directory_name"] = data["certificateDirectoryName"]
    else:
        out["certificate_directory_name"] = ""
    if data.get("certificateId") is not None:
        out["certificate_id"] = data["certificateId"]
    if data.get("directoryName") is not None:
        out["directory_name"] = data["directoryName"]
    else:
        out["directory_name"] = ""
    if data.get("okvKmsKey") is not None:
        out["okv_kms_key"] = data["okvKmsKey"]
    else:
        out["okv_kms_key"] = ""
    if data.get("okvUri") is not None:
        out["okv_uri"] = data["okvUri"]
    else:
        out["okv_uri"] = ""
    return out
