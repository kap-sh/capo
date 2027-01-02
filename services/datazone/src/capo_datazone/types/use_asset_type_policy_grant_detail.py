"""Generated from Smithy shape ``com.amazonaws.datazone#UseAssetTypePolicyGrantDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.domain_unit_id


class UseAssetTypePolicyGrantDetail(TypedDict, closed=True):
    domain_unit_id: NotRequired["capo_datazone.types.domain_unit_id.DomainUnitId"]
    """<p>The ID of the domain unit.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UseAssetTypePolicyGrantDetail) -> dict:
    out: dict = {}
    if "domain_unit_id" in value:
        out["domainUnitId"] = value["domain_unit_id"]
    return out


def _deserialize_json(data: dict) -> UseAssetTypePolicyGrantDetail:
    out: UseAssetTypePolicyGrantDetail = {}  # type: ignore[typeddict-item]
    if data.get("domainUnitId") is not None:
        out["domain_unit_id"] = data["domainUnitId"]
    return out
