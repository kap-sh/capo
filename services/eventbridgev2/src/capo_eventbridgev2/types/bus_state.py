"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#BusState``."""

from typing import Literal, TypeAlias, cast

"""<p>Lifecycle state of an event bus.</p> <ul> <li> <p>CREATING: Bus creation is in progress.</p> </li> <li> <p>CREATE_FAILED: Bus creation failed; see StateReason. The bus cannot be recovered or recreated in place: delete it with DeleteEventBus, then create a new bus.</p> </li> <li> <p>ACTIVE: Bus is fully operational and can accept events.</p> </li> <li> <p>UPDATING: Bus update is in progress.</p> </li> <li> <p>UPDATE_FAILED: Bus update failed; the bus remains operational with its previous configuration.</p> </li> <li> <p>DELETING: Bus deletion is actively in progress.</p> </li> <li> <p>DELETE_FAILED: Bus deletion failed; see StateReason. Retry DeleteEventBus after removing subscribers and event sources.</p> </li> </ul>"""
BusState: TypeAlias = Literal[
    "CREATING",
    "CREATE_FAILED",
    "UPDATING",
    "UPDATE_FAILED",
    "DELETING",
    "ACTIVE",
    "DELETE_FAILED",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: BusState) -> str:
    return value


def deserialize_cbor(data: str) -> BusState:
    return cast(BusState, data)
