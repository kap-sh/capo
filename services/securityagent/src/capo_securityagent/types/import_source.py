"""Generated from Smithy shape ``com.amazonaws.securityagent#ImportSource``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_securityagent.errors import SerializationError
from capo_securityagent.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_securityagent.types.security_requirement_artifact_list


class ImportSourceDocumentsMember(TypedDict, closed=True):
    documents: "capo_securityagent.types.security_requirement_artifact_list.SecurityRequirementArtifactList"


ImportSource: TypeAlias = ImportSourceDocumentsMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: ImportSource) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ImportSource: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "documents" in value:
        import capo_securityagent.types.security_requirement_artifact_list

        return {
            "documents": capo_securityagent.types.security_requirement_artifact_list._serialize_json(
                value["documents"]
            )
        }
    else:
        raise SerializationError("ImportSource: no variant present")


def _redact_sensitive(value: ImportSource) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "documents" in value:
        import capo_securityagent.types.security_requirement_artifact_list

        out["documents"] = (
            capo_securityagent.types.security_requirement_artifact_list._redact_sensitive(
                value["documents"]
            )
        )
    return out
