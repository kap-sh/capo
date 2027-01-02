"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#BatchDescribeEntitiesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.entity_request_list


class BatchDescribeEntitiesRequest(TypedDict, closed=True):
    entity_request_list: (
        "capo_marketplace_catalog.types.entity_request_list.EntityRequestList"
    )
    """<p>List of entity IDs and the catalogs the entities are present in.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchDescribeEntitiesRequest) -> dict:
    out: dict = {}
    import capo_marketplace_catalog.types.entity_request_list

    out["EntityRequestList"] = (
        capo_marketplace_catalog.types.entity_request_list._serialize_json(
            value["entity_request_list"]
        )
    )
    return out
