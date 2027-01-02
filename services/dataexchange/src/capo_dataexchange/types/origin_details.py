"""Generated from Smithy shape ``com.amazonaws.dataexchange#OriginDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.__string


class OriginDetails(TypedDict, closed=True):
    product_id: NotRequired["capo_dataexchange.types.__string.__string"]
    """<p>The product ID of the origin of the data set.</p>"""
    data_grant_id: NotRequired["capo_dataexchange.types.__string.__string"]
    """<p>The ID of the data grant.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OriginDetails:
    out: OriginDetails = {}  # type: ignore[typeddict-item]
    if data.get("ProductId") is not None:
        out["product_id"] = data["ProductId"]
    if data.get("DataGrantId") is not None:
        out["data_grant_id"] = data["DataGrantId"]
    return out
