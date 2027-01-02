"""Generated from Smithy shape ``com.amazonaws.assurance#ControlIntentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.control_intent

ControlIntentList: TypeAlias = list["capo_assurance.types.control_intent.ControlIntent"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ControlIntentList) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> ControlIntentList:
    return [item for item in data if item is not None]
