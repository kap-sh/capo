"""Generated from Smithy shape ``com.amazonaws.clouddirectory#BatchGetObjectAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.attribute_name_list
    import capo_clouddirectory.types.object_reference
    import capo_clouddirectory.types.schema_facet


class BatchGetObjectAttributes(TypedDict, closed=True):
    object_reference: "capo_clouddirectory.types.object_reference.ObjectReference"
    """<p>Reference that identifies the object whose attributes will be retrieved.</p>"""
    schema_facet: "capo_clouddirectory.types.schema_facet.SchemaFacet"
    """<p>Identifier for the facet whose attributes will be retrieved. See <a>SchemaFacet</a> for details.</p>"""
    attribute_names: "capo_clouddirectory.types.attribute_name_list.AttributeNameList"
    """<p>List of attribute names whose values will be retrieved.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetObjectAttributes) -> dict:
    out: dict = {}
    import capo_clouddirectory.types.object_reference

    out["ObjectReference"] = capo_clouddirectory.types.object_reference._serialize_json(
        value["object_reference"]
    )
    import capo_clouddirectory.types.schema_facet

    out["SchemaFacet"] = capo_clouddirectory.types.schema_facet._serialize_json(
        value["schema_facet"]
    )
    import capo_clouddirectory.types.attribute_name_list

    out["AttributeNames"] = (
        capo_clouddirectory.types.attribute_name_list._serialize_json(
            value["attribute_names"]
        )
    )
    return out
