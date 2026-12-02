"""Generated from Smithy shape ``com.amazonaws.assurance#ResourceActivitiesQueryStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The state of a resource activities query.</p>"""
ResourceActivitiesQueryStatus: TypeAlias = Literal[
    "RUNNING",
    "COMPLETE",
    "FAILED",
    "EXPIRED",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ResourceActivitiesQueryStatus) -> str:
    return value


def deserialize_cbor(data: str) -> ResourceActivitiesQueryStatus:
    return cast(ResourceActivitiesQueryStatus, data)
