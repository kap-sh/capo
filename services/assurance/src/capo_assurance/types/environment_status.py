"""Generated from Smithy shape ``com.amazonaws.assurance#EnvironmentStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The current lifecycle state of the environment.</p>"""
EnvironmentStatus: TypeAlias = Literal["CREATED",]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EnvironmentStatus) -> str:
    return value


def deserialize_cbor(data: str) -> EnvironmentStatus:
    return cast(EnvironmentStatus, data)
