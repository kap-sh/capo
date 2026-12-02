"""Generated from Smithy shape ``com.amazonaws.assurance#EvidenceFilterName``."""

from typing import Literal, TypeAlias, cast

"""<p>An attribute of an evidence item that <code>ListEvidence</code> can filter on. The <code>framework</code>, <code>framework-version</code>, and <code>control-id</code> filters match an evidence item when one of its linked controls matches all of them.</p>"""
EvidenceFilterName: TypeAlias = Literal[
    "evidence-id",
    "status",
    "framework",
    "framework-version",
    "control-id",
    "purpose",
    "connection-type",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EvidenceFilterName) -> str:
    return value


def deserialize_cbor(data: str) -> EvidenceFilterName:
    return cast(EvidenceFilterName, data)
