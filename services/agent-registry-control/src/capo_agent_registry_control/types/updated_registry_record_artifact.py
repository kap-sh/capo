"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#UpdatedRegistryRecordArtifact``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.registry_record_artifact_upload


class UpdatedRegistryRecordArtifact(TypedDict, closed=True):
    optional_value: NotRequired[
        "capo_agent_registry_control.types.registry_record_artifact_upload.RegistryRecordArtifactUpload"
    ]
    """<p>The skill package to upload. It replaces the record's current package or its synchronized content.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdatedRegistryRecordArtifact) -> dict:
    out: dict = {}
    if "optional_value" in value:
        import capo_agent_registry_control.types.registry_record_artifact_upload

        out["optionalValue"] = (
            capo_agent_registry_control.types.registry_record_artifact_upload.serialize_json(
                value["optional_value"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdatedRegistryRecordArtifact:
    out: UpdatedRegistryRecordArtifact = {}  # type: ignore[typeddict-item]
    if data.get("optionalValue") is not None:
        import capo_agent_registry_control.types.registry_record_artifact_upload

        out["optional_value"] = (
            capo_agent_registry_control.types.registry_record_artifact_upload.deserialize_json(
                data["optionalValue"]
            )
        )
    return out


def redact_sensitive(value: UpdatedRegistryRecordArtifact) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "optional_value" in value:
        import capo_agent_registry_control.types.registry_record_artifact_upload

        out["optional_value"] = (
            capo_agent_registry_control.types.registry_record_artifact_upload.redact_sensitive(
                value["optional_value"]
            )
        )
    return out
