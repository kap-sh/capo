"""Generated from Smithy shape ``com.amazonaws.docdb#DBClusterSnapshotAttribute``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_docdb._protocol.xml import Element

if TYPE_CHECKING:
    import capo_docdb.types.attribute_value_list
    import capo_docdb.types.string


class DBClusterSnapshotAttribute(TypedDict, closed=True):
    attribute_name: NotRequired["capo_docdb.types.string.String"]
    """<p>The name of the manual cluster snapshot attribute.</p> <p>The attribute named <code>restore</code> refers to the list of Amazon Web Services accounts that have permission to copy or restore the manual cluster snapshot.</p>"""
    attribute_values: NotRequired[
        "capo_docdb.types.attribute_value_list.AttributeValueList"
    ]
    """<p>The values for the manual cluster snapshot attribute.</p> <p>If the <code>AttributeName</code> field is set to <code>restore</code>, then this element returns a list of IDs of the Amazon Web Services accounts that are authorized to copy or restore the manual cluster snapshot. If a value of <code>all</code> is in the list, then the manual cluster snapshot is public and available for any Amazon Web Services account to copy or restore.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBClusterSnapshotAttribute:
    out: DBClusterSnapshotAttribute = {}  # type: ignore[typeddict-item]
    child_attribute_name = el.find("AttributeName")
    if child_attribute_name is not None:
        out["attribute_name"] = str(child_attribute_name.text or "")
    child_attribute_values = el.find("AttributeValues")
    if child_attribute_values is not None:
        import capo_docdb.types.attribute_value_list

        out["attribute_values"] = (
            capo_docdb.types.attribute_value_list._deserialize_query(
                child_attribute_values
            )
        )
    return out
