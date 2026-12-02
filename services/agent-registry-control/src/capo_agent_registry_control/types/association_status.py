"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#AssociationStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of an association between a registry record and a publisher:</p> <ul> <li> <p> <code>PENDING_APPROVAL</code> - The association is waiting for a curator to approve or reject it.</p> </li> <li> <p> <code>APPROVED</code> - A curator approved the association.</p> </li> <li> <p> <code>REJECTED</code> - A curator rejected the association.</p> </li> <li> <p> <code>SUSPENDED</code> - The association was approved but is suspended, for example because the publisher's domain could no longer be verified. <code>statusReason</code>, when present, describes why.</p> </li> </ul>"""
AssociationStatus: TypeAlias = Literal[
    "PENDING_APPROVAL",
    "APPROVED",
    "REJECTED",
    "SUSPENDED",
]


# --- restJson1 ser/de ---
def serialize_json(value: AssociationStatus) -> str:
    return value


def deserialize_json(data: str) -> AssociationStatus:
    return cast(AssociationStatus, data)
