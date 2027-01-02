"""Generated from Smithy shape ``com.amazonaws.rolesanywhere#Source``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rolesanywhere.types.source_data
    import capo_rolesanywhere.types.trust_anchor_type


class Source(TypedDict, closed=True):
    source_type: NotRequired[
        "capo_rolesanywhere.types.trust_anchor_type.TrustAnchorType"
    ]
    """<p>The type of the trust anchor. </p>"""
    source_data: NotRequired["capo_rolesanywhere.types.source_data.SourceData"]
    """<p>The data field of the trust anchor depending on its type. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Source) -> dict:
    out: dict = {}
    if "source_type" in value:
        out["sourceType"] = value["source_type"]
    if "source_data" in value:
        import capo_rolesanywhere.types.source_data

        out["sourceData"] = capo_rolesanywhere.types.source_data._serialize_json(
            value["source_data"]
        )
    return out


def _deserialize_json(data: dict) -> Source:
    out: Source = {}  # type: ignore[typeddict-item]
    if data.get("sourceType") is not None:
        out["source_type"] = data["sourceType"]
    if data.get("sourceData") is not None:
        import capo_rolesanywhere.types.source_data

        out["source_data"] = capo_rolesanywhere.types.source_data._deserialize_json(
            data["sourceData"]
        )
    return out
