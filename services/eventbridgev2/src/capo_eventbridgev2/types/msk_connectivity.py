"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#MskConnectivity``."""

from typing import Literal, TypeAlias, cast

"""<p>How the service connects to an Amazon MSK cluster. PUBLIC connects through the cluster's public access; PRIVATE connects through the cluster's multi-VPC private connectivity.</p>"""
MskConnectivity: TypeAlias = Literal[
    "PUBLIC",
    "PRIVATE",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: MskConnectivity) -> str:
    return value


def _deserialize_cbor(data: str) -> MskConnectivity:
    return cast(MskConnectivity, data)
