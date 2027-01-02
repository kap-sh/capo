"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#MskAcks``."""

from typing import Literal, TypeAlias, cast

"""<p>Producer acknowledgement mode. ALL waits for all in-sync replicas; LEADER waits for the partition leader only.</p>"""
MskAcks: TypeAlias = Literal[
    "ALL",
    "LEADER",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: MskAcks) -> str:
    return value


def _deserialize_cbor(data: str) -> MskAcks:
    return cast(MskAcks, data)
