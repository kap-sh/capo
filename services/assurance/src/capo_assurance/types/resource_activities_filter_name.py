"""Generated from Smithy shape ``com.amazonaws.assurance#ResourceActivitiesFilterName``."""

from typing import Literal, TypeAlias

"""<p>An attribute that <code>StartResourceActivitiesQuery</code> can filter on. The only supported value is <code>sessionId</code>.</p>"""
ResourceActivitiesFilterName: TypeAlias = Literal["sessionId",]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ResourceActivitiesFilterName) -> str:
    return value
