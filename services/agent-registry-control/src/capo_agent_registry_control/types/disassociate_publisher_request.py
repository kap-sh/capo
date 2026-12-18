"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#DisassociatePublisherRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.registry_record_arn


class DisassociatePublisherRequest(TypedDict, closed=True):
    record_arn: (
        "capo_agent_registry_control.types.registry_record_arn.RegistryRecordArn"
    )
    """<p>The Amazon Resource Name (ARN) of the registry record to disassociate from its publisher.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DisassociatePublisherRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DisassociatePublisherRequest:
    out: DisassociatePublisherRequest = {}  # type: ignore[typeddict-item]
    if data.get("recordArn") is not None:
        out["record_arn"] = data["recordArn"]
    else:
        out["record_arn"] = ""
    return out
