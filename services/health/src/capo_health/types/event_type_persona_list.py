"""Generated from Smithy shape ``com.amazonaws.health#EventTypePersonaList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.event_type_persona

EventTypePersonaList: TypeAlias = list[
    "capo_health.types.event_type_persona.EventTypePersona"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EventTypePersonaList) -> list:
    import capo_health.types.event_type_persona

    out: list = []
    for item in value:
        out.append(capo_health.types.event_type_persona._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> EventTypePersonaList:
    import capo_health.types.event_type_persona

    out: EventTypePersonaList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_health.types.event_type_persona._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EventTypePersonaList) -> list:
    import capo_health.types.event_type_persona

    out: list = []
    for item in value:
        out.append(capo_health.types.event_type_persona._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> EventTypePersonaList:
    import capo_health.types.event_type_persona

    out: EventTypePersonaList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_health.types.event_type_persona._deserialize_cbor(item))
    return out
