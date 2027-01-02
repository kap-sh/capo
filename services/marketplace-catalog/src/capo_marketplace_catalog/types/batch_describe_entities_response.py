"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#BatchDescribeEntitiesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.entity_details
    import capo_marketplace_catalog.types.errors


class BatchDescribeEntitiesResponse(TypedDict, closed=True):
    entity_details: NotRequired[
        "capo_marketplace_catalog.types.entity_details.EntityDetails"
    ]
    """<p>Details about each entity.</p>"""
    errors: NotRequired["capo_marketplace_catalog.types.errors.Errors"]
    """<p>A map of errors returned, with <code>EntityId</code> as the key and <code>errorDetail</code> as the value.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchDescribeEntitiesResponse:
    out: BatchDescribeEntitiesResponse = {}  # type: ignore[typeddict-item]
    if data.get("EntityDetails") is not None:
        import capo_marketplace_catalog.types.entity_details

        out["entity_details"] = (
            capo_marketplace_catalog.types.entity_details._deserialize_json(
                data["EntityDetails"]
            )
        )
    if data.get("Errors") is not None:
        import capo_marketplace_catalog.types.errors

        out["errors"] = capo_marketplace_catalog.types.errors._deserialize_json(
            data["Errors"]
        )
    return out
