"""Generated from Smithy shape ``com.amazonaws.backupexternal#GetAgentDownloadOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.sensitive_string


class GetAgentDownloadOutput(TypedDict, closed=True):
    agent_download_url: "capo_backup_external.types.sensitive_string.SensitiveString"
    """The URL to download the agent installer."""
    agent_version: "str"
    """The version of the agent available for download."""
    signing_certificate_download_url: NotRequired[
        "capo_backup_external.types.sensitive_string.SensitiveString"
    ]
    """Public URL of the certificate that signed the installer."""
    agent_certificate_bundle_download_url: NotRequired[
        "capo_backup_external.types.sensitive_string.SensitiveString"
    ]
    """Presigned URL for this appliance's agent certificate bundle, passed to the agent installer. Valid for 15 minutes."""


# --- restJson1 ser/de ---
def serialize_json(value: GetAgentDownloadOutput) -> dict:
    out: dict = {}
    out["AgentDownloadUrl"] = value["agent_download_url"]
    out["AgentVersion"] = value["agent_version"]
    if "signing_certificate_download_url" in value:
        out["SigningCertificateDownloadUrl"] = value["signing_certificate_download_url"]
    if "agent_certificate_bundle_download_url" in value:
        out["AgentCertificateBundleDownloadUrl"] = value[
            "agent_certificate_bundle_download_url"
        ]
    return out


def deserialize_json(data: dict) -> GetAgentDownloadOutput:
    out: GetAgentDownloadOutput = {}  # type: ignore[typeddict-item]
    if data.get("AgentDownloadUrl") is not None:
        out["agent_download_url"] = data["AgentDownloadUrl"]
    else:
        out["agent_download_url"] = ""
    if data.get("AgentVersion") is not None:
        out["agent_version"] = data["AgentVersion"]
    else:
        out["agent_version"] = ""
    if data.get("SigningCertificateDownloadUrl") is not None:
        out["signing_certificate_download_url"] = data["SigningCertificateDownloadUrl"]
    if data.get("AgentCertificateBundleDownloadUrl") is not None:
        out["agent_certificate_bundle_download_url"] = data[
            "AgentCertificateBundleDownloadUrl"
        ]
    return out


def redact_sensitive(value: GetAgentDownloadOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "agent_download_url" in value:
        out["agent_download_url"] = "*** Sensitive Data Redacted ***"
    if "signing_certificate_download_url" in value:
        out["signing_certificate_download_url"] = "*** Sensitive Data Redacted ***"
    if "agent_certificate_bundle_download_url" in value:
        out["agent_certificate_bundle_download_url"] = "*** Sensitive Data Redacted ***"
    return out
