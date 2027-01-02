"""Generated from Smithy shape ``com.amazonaws.clouddirectory#AddFacetToObjectRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.arn
    import capo_clouddirectory.types.attribute_key_and_value_list
    import capo_clouddirectory.types.object_reference
    import capo_clouddirectory.types.schema_facet


class AddFacetToObjectRequest(TypedDict, closed=True):
    directory_arn: "capo_clouddirectory.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) that is associated with the <a>Directory</a> where the object resides. For more information, see <a>arns</a>.</p>"""
    schema_facet: "capo_clouddirectory.types.schema_facet.SchemaFacet"
    """<p>Identifiers for the facet that you are adding to the object. See <a>SchemaFacet</a> for details.</p>"""
    object_attribute_list: NotRequired[
        "capo_clouddirectory.types.attribute_key_and_value_list.AttributeKeyAndValueList"
    ]
    """<p>Attributes on the facet that you are adding to the object.</p>"""
    object_reference: "capo_clouddirectory.types.object_reference.ObjectReference"
    """<p>A reference to the object you are adding the specified facet to.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AddFacetToObjectRequest) -> dict:
    out: dict = {}
    import capo_clouddirectory.types.schema_facet

    out["SchemaFacet"] = capo_clouddirectory.types.schema_facet._serialize_json(
        value["schema_facet"]
    )
    if "object_attribute_list" in value:
        import capo_clouddirectory.types.attribute_key_and_value_list

        out["ObjectAttributeList"] = (
            capo_clouddirectory.types.attribute_key_and_value_list._serialize_json(
                value["object_attribute_list"]
            )
        )
    import capo_clouddirectory.types.object_reference

    out["ObjectReference"] = capo_clouddirectory.types.object_reference._serialize_json(
        value["object_reference"]
    )
    return out
