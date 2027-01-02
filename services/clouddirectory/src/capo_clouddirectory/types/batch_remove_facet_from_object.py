"""Generated from Smithy shape ``com.amazonaws.clouddirectory#BatchRemoveFacetFromObject``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.object_reference
    import capo_clouddirectory.types.schema_facet


class BatchRemoveFacetFromObject(TypedDict, closed=True):
    schema_facet: "capo_clouddirectory.types.schema_facet.SchemaFacet"
    """<p>The facet to remove from the object.</p>"""
    object_reference: "capo_clouddirectory.types.object_reference.ObjectReference"
    """<p>A reference to the object whose facet will be removed.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchRemoveFacetFromObject) -> dict:
    out: dict = {}
    import capo_clouddirectory.types.schema_facet

    out["SchemaFacet"] = capo_clouddirectory.types.schema_facet._serialize_json(
        value["schema_facet"]
    )
    import capo_clouddirectory.types.object_reference

    out["ObjectReference"] = capo_clouddirectory.types.object_reference._serialize_json(
        value["object_reference"]
    )
    return out
