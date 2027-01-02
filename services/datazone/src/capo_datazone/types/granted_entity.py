"""Generated from Smithy shape ``com.amazonaws.datazone#GrantedEntity``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_datazone.errors import DeserializationError
from capo_datazone.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_datazone.types.listing_revision


class GrantedEntityListingMember(TypedDict, closed=True):
    listing: "capo_datazone.types.listing_revision.ListingRevision"


GrantedEntity: TypeAlias = GrantedEntityListingMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GrantedEntity:
    if data.get("listing") is not None:
        import capo_datazone.types.listing_revision

        return {
            "listing": capo_datazone.types.listing_revision._deserialize_json(
                data["listing"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("GrantedEntity: no recognized variant key")
