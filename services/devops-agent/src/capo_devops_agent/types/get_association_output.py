"""Generated from Smithy shape ``com.amazonaws.devopsagent#GetAssociationOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_devops_agent.errors import DeserializationError

if TYPE_CHECKING:
    import capo_devops_agent.types.association


class GetAssociationOutput(TypedDict, closed=True):
    association: "capo_devops_agent.types.association.Association"


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAssociationOutput:
    out: GetAssociationOutput = {}  # type: ignore[typeddict-item]
    if data.get("association") is not None:
        import capo_devops_agent.types.association

        out["association"] = capo_devops_agent.types.association._deserialize_json(
            data["association"]
        )
    else:
        raise DeserializationError("GetAssociationOutput.association required")
    return out


def _redact_sensitive(value: GetAssociationOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "association" in value:
        import capo_devops_agent.types.association

        out["association"] = capo_devops_agent.types.association._redact_sensitive(
            value["association"]
        )
    return out
