"""Generated from Smithy shape ``com.amazonaws.rds#DBSnapshotAttributesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_snapshot_attribute_list
    import capo_rds.types.string


class DBSnapshotAttributesResult(TypedDict, closed=True):
    db_snapshot_identifier: NotRequired["capo_rds.types.string.String"]
    """<p>The identifier of the manual DB snapshot that the attributes apply to.</p>"""
    db_snapshot_attributes: NotRequired[
        "capo_rds.types.db_snapshot_attribute_list.DBSnapshotAttributeList"
    ]
    """<p>The list of attributes and values for the manual DB snapshot.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBSnapshotAttributesResult:
    out: DBSnapshotAttributesResult = {}  # type: ignore[typeddict-item]
    child_db_snapshot_identifier = el.find("DBSnapshotIdentifier")
    if child_db_snapshot_identifier is not None:
        out["db_snapshot_identifier"] = str(child_db_snapshot_identifier.text or "")
    child_db_snapshot_attributes = el.find("DBSnapshotAttributes")
    if child_db_snapshot_attributes is not None:
        import capo_rds.types.db_snapshot_attribute_list

        out["db_snapshot_attributes"] = (
            capo_rds.types.db_snapshot_attribute_list._deserialize_query(
                child_db_snapshot_attributes
            )
        )
    return out
