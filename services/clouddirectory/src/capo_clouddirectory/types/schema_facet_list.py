"""Generated from Smithy shape ``com.amazonaws.clouddirectory#SchemaFacetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_clouddirectory.types.schema_facet

SchemaFacetList: TypeAlias = list["capo_clouddirectory.types.schema_facet.SchemaFacet"]


# --- restJson1 ser/de ---
def _serialize_json(value: SchemaFacetList) -> list:
    import capo_clouddirectory.types.schema_facet

    out: list = []
    for item in value:
        out.append(capo_clouddirectory.types.schema_facet._serialize_json(item))
    return out


def _deserialize_json(data: list) -> SchemaFacetList:
    import capo_clouddirectory.types.schema_facet

    out: SchemaFacetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_clouddirectory.types.schema_facet._deserialize_json(item))
    return out
