"""Generated from Smithy shape ``com.amazonaws.datazone#GetAssetTypeInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.asset_type_identifier
    import capo_datazone.types.domain_id
    import capo_datazone.types.revision


class GetAssetTypeInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the Amazon DataZone domain in which the asset type exists.</p>"""
    identifier: "capo_datazone.types.asset_type_identifier.AssetTypeIdentifier"
    """<p>The ID of the asset type.</p>"""
    revision: NotRequired["capo_datazone.types.revision.Revision"]
    """<p>The revision of the asset type.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetAssetTypeInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetAssetTypeInput:
    out: GetAssetTypeInput = {}  # type: ignore[typeddict-item]
    if data.get("domainIdentifier") is not None:
        out["domain_identifier"] = data["domainIdentifier"]
    else:
        out["domain_identifier"] = ""
    if data.get("identifier") is not None:
        out["identifier"] = data["identifier"]
    else:
        out["identifier"] = ""
    if data.get("revision") is not None:
        out["revision"] = data["revision"]
    return out
