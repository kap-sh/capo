"""Generated from Smithy shape ``com.amazonaws.pi#AuthorizedActionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pi.types.fine_grained_action

AuthorizedActionsList: TypeAlias = list[
    "capo_pi.types.fine_grained_action.FineGrainedAction"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AuthorizedActionsList) -> list:
    import capo_pi.types.fine_grained_action

    out: list = []
    for item in value:
        out.append(capo_pi.types.fine_grained_action._serialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AuthorizedActionsList) -> list:
    import capo_pi.types.fine_grained_action

    out: list = []
    for item in value:
        out.append(capo_pi.types.fine_grained_action._serialize_cbor(item))
    return out
