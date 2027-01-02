"""Generated from Smithy shape ``com.amazonaws.devopsagent#UpdateAssociationOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_devops_agent.errors import DeserializationError

if TYPE_CHECKING:
    import capo_devops_agent.types.association
    import capo_devops_agent.types.generic_webhook


class UpdateAssociationOutput(TypedDict, closed=True):
    association: "capo_devops_agent.types.association.Association"
    webhook: NotRequired["capo_devops_agent.types.generic_webhook.GenericWebhook"]
    """<p>Generic webhook configuration</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateAssociationOutput:
    out: UpdateAssociationOutput = {}  # type: ignore[typeddict-item]
    if data.get("association") is not None:
        import capo_devops_agent.types.association

        out["association"] = capo_devops_agent.types.association._deserialize_json(
            data["association"]
        )
    else:
        raise DeserializationError("UpdateAssociationOutput.association required")
    if data.get("webhook") is not None:
        import capo_devops_agent.types.generic_webhook

        out["webhook"] = capo_devops_agent.types.generic_webhook._deserialize_json(
            data["webhook"]
        )
    return out


def _redact_sensitive(value: UpdateAssociationOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "association" in value:
        import capo_devops_agent.types.association

        out["association"] = capo_devops_agent.types.association._redact_sensitive(
            value["association"]
        )
    if "webhook" in value:
        import capo_devops_agent.types.generic_webhook

        out["webhook"] = capo_devops_agent.types.generic_webhook._redact_sensitive(
            value["webhook"]
        )
    return out
