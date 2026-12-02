"""Generated from Smithy shape ``com.amazonaws.assurance#ReleaseStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The lifecycle state of a managed resource.</p>"""
ReleaseStatus: TypeAlias = Literal[
    "ACTIVE",
    "PENDING",
    "PRE_PROD",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ReleaseStatus) -> str:
    return value


def deserialize_cbor(data: str) -> ReleaseStatus:
    return cast(ReleaseStatus, data)
