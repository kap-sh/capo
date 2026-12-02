"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#RegistryRecordArtifactUpload``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.artifact_content
    import capo_agent_registry_control.types.sha256_hash


class RegistryRecordArtifactUpload(TypedDict, closed=True):
    content: "capo_agent_registry_control.types.artifact_content.ArtifactContent"
    """<p>The ZIP archive of the skill package, up to 5 MiB (5,242,880 bytes). In a JSON request, the content is base64-encoded. The Amazon Web Services SDKs encode it for you.</p>"""
    sha256: NotRequired["capo_agent_registry_control.types.sha256_hash.Sha256Hash"]
    """<p>The optional SHA-256 checksum of the ZIP archive, as 64 lowercase hexadecimal characters, computed over the archive's bytes rather than its base64 text. If it doesn't match the content, the request fails with a <code>ValidationException</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: RegistryRecordArtifactUpload) -> dict:
    out: dict = {}
    import capo_agent_registry_control.types.artifact_content

    out["content"] = capo_agent_registry_control.types.artifact_content.serialize_json(
        value["content"]
    )
    if "sha256" in value:
        out["sha256"] = value["sha256"]
    return out


def deserialize_json(data: dict) -> RegistryRecordArtifactUpload:
    out: RegistryRecordArtifactUpload = {}  # type: ignore[typeddict-item]
    if data.get("content") is not None:
        import capo_agent_registry_control.types.artifact_content

        out["content"] = (
            capo_agent_registry_control.types.artifact_content.deserialize_json(
                data["content"]
            )
        )
    else:
        out["content"] = b""
    if data.get("sha256") is not None:
        out["sha256"] = data["sha256"]
    return out


def redact_sensitive(value: RegistryRecordArtifactUpload) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "content" in value:
        out["content"] = "*** Sensitive Data Redacted ***"
    return out
