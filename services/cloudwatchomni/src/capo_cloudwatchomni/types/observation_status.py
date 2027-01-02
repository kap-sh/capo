"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ObservationStatus``."""

from typing import Literal, TypeAlias, cast

"""The lifecycle status of an observation. ACTIVE and INACTIVE are reversible — an observation transitions between the two states in both directions."""
ObservationStatus: TypeAlias = Literal[
    "ACTIVE",
    "INACTIVE",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ObservationStatus) -> str:
    return value


def _deserialize_cbor(data: str) -> ObservationStatus:
    return cast(ObservationStatus, data)
