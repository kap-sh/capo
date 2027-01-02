"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#CapacityReservationPreferenceEnum``."""

from typing import Literal, TypeAlias

CapacityReservationPreferenceEnum: TypeAlias = Literal[
    "capacity-reservations-only",
    "open",
    "none",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CapacityReservationPreferenceEnum) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CapacityReservationPreferenceEnum) -> str:
    return value
