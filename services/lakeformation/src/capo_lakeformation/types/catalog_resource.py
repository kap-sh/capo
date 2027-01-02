"""Generated from Smithy shape ``com.amazonaws.lakeformation#CatalogResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.catalog_id_string


class CatalogResource(TypedDict, closed=True):
    id: NotRequired["capo_lakeformation.types.catalog_id_string.CatalogIdString"]
    """<p>An identifier for the catalog resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CatalogResource) -> dict:
    out: dict = {}
    if "id" in value:
        out["Id"] = value["id"]
    return out


def _deserialize_json(data: dict) -> CatalogResource:
    out: CatalogResource = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    return out
