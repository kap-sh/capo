"""Generated from Smithy shape ``com.amazonaws.clouddirectory#UpdateFacetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.arn
    import capo_clouddirectory.types.facet_attribute_update_list
    import capo_clouddirectory.types.facet_name
    import capo_clouddirectory.types.object_type


class UpdateFacetRequest(TypedDict, closed=True):
    schema_arn: "capo_clouddirectory.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) that is associated with the <a>Facet</a>. For more information, see <a>arns</a>.</p>"""
    name: "capo_clouddirectory.types.facet_name.FacetName"
    """<p>The name of the facet.</p>"""
    attribute_updates: NotRequired[
        "capo_clouddirectory.types.facet_attribute_update_list.FacetAttributeUpdateList"
    ]
    """<p>List of attributes that need to be updated in a given schema <a>Facet</a>. Each attribute is followed by <code>AttributeAction</code>, which specifies the type of update operation to perform. </p>"""
    object_type: NotRequired["capo_clouddirectory.types.object_type.ObjectType"]
    """<p>The object type that is associated with the facet. See <a>CreateFacetRequest$ObjectType</a> for more details.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateFacetRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    if "attribute_updates" in value:
        import capo_clouddirectory.types.facet_attribute_update_list

        out["AttributeUpdates"] = (
            capo_clouddirectory.types.facet_attribute_update_list._serialize_json(
                value["attribute_updates"]
            )
        )
    if "object_type" in value:
        import capo_clouddirectory.types.object_type

        out["ObjectType"] = capo_clouddirectory.types.object_type._serialize_json(
            value["object_type"]
        )
    return out
