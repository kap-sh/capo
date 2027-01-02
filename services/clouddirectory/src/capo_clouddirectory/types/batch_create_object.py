"""Generated from Smithy shape ``com.amazonaws.clouddirectory#BatchCreateObject``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.attribute_key_and_value_list
    import capo_clouddirectory.types.batch_reference_name
    import capo_clouddirectory.types.link_name
    import capo_clouddirectory.types.object_reference
    import capo_clouddirectory.types.schema_facet_list


class BatchCreateObject(TypedDict, closed=True):
    schema_facet: "capo_clouddirectory.types.schema_facet_list.SchemaFacetList"
    """<p>A list of <code>FacetArns</code> that will be associated with the object. For more information, see <a>arns</a>.</p>"""
    object_attribute_list: "capo_clouddirectory.types.attribute_key_and_value_list.AttributeKeyAndValueList"
    """<p>An attribute map, which contains an attribute ARN as the key and attribute value as the map value.</p>"""
    parent_reference: NotRequired[
        "capo_clouddirectory.types.object_reference.ObjectReference"
    ]
    """<p>If specified, the parent reference to which this object will be attached.</p>"""
    link_name: NotRequired["capo_clouddirectory.types.link_name.LinkName"]
    """<p>The name of the link.</p>"""
    batch_reference_name: NotRequired[
        "capo_clouddirectory.types.batch_reference_name.BatchReferenceName"
    ]
    """<p>The batch reference name. See <a href="https://docs.aws.amazon.com/clouddirectory/latest/developerguide/transaction_support.html">Transaction Support</a> for more information.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchCreateObject) -> dict:
    out: dict = {}
    import capo_clouddirectory.types.schema_facet_list

    out["SchemaFacet"] = capo_clouddirectory.types.schema_facet_list._serialize_json(
        value["schema_facet"]
    )
    import capo_clouddirectory.types.attribute_key_and_value_list

    out["ObjectAttributeList"] = (
        capo_clouddirectory.types.attribute_key_and_value_list._serialize_json(
            value["object_attribute_list"]
        )
    )
    if "parent_reference" in value:
        import capo_clouddirectory.types.object_reference

        out["ParentReference"] = (
            capo_clouddirectory.types.object_reference._serialize_json(
                value["parent_reference"]
            )
        )
    if "link_name" in value:
        out["LinkName"] = value["link_name"]
    if "batch_reference_name" in value:
        out["BatchReferenceName"] = value["batch_reference_name"]
    return out
