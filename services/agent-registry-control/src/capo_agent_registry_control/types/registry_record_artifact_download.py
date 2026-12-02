"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#RegistryRecordArtifactDownload``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.presigned_download_url
    import capo_agent_registry_control.types.sha256_hash


class RegistryRecordArtifactDownload(TypedDict, closed=True):
    sha256: NotRequired["capo_agent_registry_control.types.sha256_hash.Sha256Hash"]
    """<p>The SHA-256 checksum of the package, as 64 lowercase hexadecimal characters. The download response carries no signature that you can check, so compare the checksum of the file that you download with this value before you use the package.</p>"""
    download_url: NotRequired[
        "capo_agent_registry_control.types.presigned_download_url.PresignedDownloadUrl"
    ]
    """<p>A presigned Amazon S3 URL that downloads the package. The URL is valid for up to 5 minutes, and the response doesn't include its expiry time. To get a new URL, call the operation again. Anyone who has the URL can download the package until it expires, so don't log, store, or share it.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: RegistryRecordArtifactDownload) -> dict:
    out: dict = {}
    if "sha256" in value:
        out["sha256"] = value["sha256"]
    if "download_url" in value:
        out["downloadUrl"] = value["download_url"]
    return out


def deserialize_json(data: dict) -> RegistryRecordArtifactDownload:
    out: RegistryRecordArtifactDownload = {}  # type: ignore[typeddict-item]
    if data.get("sha256") is not None:
        out["sha256"] = data["sha256"]
    if data.get("downloadUrl") is not None:
        out["download_url"] = data["downloadUrl"]
    return out


def redact_sensitive(value: RegistryRecordArtifactDownload) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "download_url" in value:
        out["download_url"] = "*** Sensitive Data Redacted ***"
    return out
