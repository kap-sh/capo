"""Generated from Smithy shape ``com.amazonaws.clouddirectory#Facet``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.facet_name
    import capo_clouddirectory.types.facet_style
    import capo_clouddirectory.types.object_type


class Facet(TypedDict, closed=True):
    name: NotRequired["capo_clouddirectory.types.facet_name.FacetName"]
    """<p>The name of the <a>Facet</a>.</p>"""
    object_type: NotRequired["capo_clouddirectory.types.object_type.ObjectType"]
    """<p>The object type that is associated with the facet. See <a>CreateFacetRequest$ObjectType</a> for more details.</p>"""
    facet_style: NotRequired["capo_clouddirectory.types.facet_style.FacetStyle"]
    """<p>There are two different styles that you can define on any given facet, <code>Static</code> and <code>Dynamic</code>. For static facets, all attributes must be defined in the schema. For dynamic facets, attributes can be defined during data plane operations.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Facet:
    out: Facet = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("ObjectType") is not None:
        import capo_clouddirectory.types.object_type

        out["object_type"] = capo_clouddirectory.types.object_type._deserialize_json(
            data["ObjectType"]
        )
    if data.get("FacetStyle") is not None:
        import capo_clouddirectory.types.facet_style

        out["facet_style"] = capo_clouddirectory.types.facet_style._deserialize_json(
            data["FacetStyle"]
        )
    return out
