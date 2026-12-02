"""Generated from Smithy shape ``com.amazonaws.assurance#ResourceActivitiesFilterName``."""

from typing import Literal, TypeAlias, cast

"""<p>An attribute that <code>StartResourceActivitiesQuery</code> can filter on. The only supported value is <code>sessionId</code>.</p>"""
ResourceActivitiesFilterName: TypeAlias = Literal["sessionId",]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ResourceActivitiesFilterName) -> str:
    return value


def deserialize_cbor(data: str) -> ResourceActivitiesFilterName:
    return cast(ResourceActivitiesFilterName, data)
