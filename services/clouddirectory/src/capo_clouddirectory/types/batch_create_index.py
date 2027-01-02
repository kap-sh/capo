"""Generated from Smithy shape ``com.amazonaws.clouddirectory#BatchCreateIndex``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.attribute_key_list
    import capo_clouddirectory.types.batch_reference_name
    import capo_clouddirectory.types.bool
    import capo_clouddirectory.types.link_name
    import capo_clouddirectory.types.object_reference


class BatchCreateIndex(TypedDict, closed=True):
    ordered_indexed_attribute_list: (
        "capo_clouddirectory.types.attribute_key_list.AttributeKeyList"
    )
    """<p>Specifies the attributes that should be indexed on. Currently only a single attribute is supported.</p>"""
    is_unique: "capo_clouddirectory.types.bool.Bool"
    """<p>Indicates whether the attribute that is being indexed has unique values or not.</p>"""
    parent_reference: NotRequired[
        "capo_clouddirectory.types.object_reference.ObjectReference"
    ]
    """<p>A reference to the parent object that contains the index object.</p>"""
    link_name: NotRequired["capo_clouddirectory.types.link_name.LinkName"]
    """<p>The name of the link between the parent object and the index object.</p>"""
    batch_reference_name: NotRequired[
        "capo_clouddirectory.types.batch_reference_name.BatchReferenceName"
    ]
    """<p>The batch reference name. See <a href="https://docs.aws.amazon.com/clouddirectory/latest/developerguide/transaction_support.html">Transaction Support</a> for more information.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchCreateIndex) -> dict:
    out: dict = {}
    import capo_clouddirectory.types.attribute_key_list

    out["OrderedIndexedAttributeList"] = (
        capo_clouddirectory.types.attribute_key_list._serialize_json(
            value["ordered_indexed_attribute_list"]
        )
    )
    out["IsUnique"] = value.get("is_unique", False)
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
