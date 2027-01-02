"""Generated from Smithy shape ``com.amazonaws.docdbelastic#CreateClusterSnapshotInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_docdb_elastic.types.tag_map


class CreateClusterSnapshotInput(TypedDict, closed=True):
    cluster_arn: "str"
    """<p>The ARN identifier of the elastic cluster of which you want to create a snapshot.</p>"""
    snapshot_name: "str"
    """<p>The name of the new elastic cluster snapshot.</p>"""
    tags: NotRequired["capo_docdb_elastic.types.tag_map.TagMap"]
    """<p>The tags to be assigned to the new elastic cluster snapshot.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateClusterSnapshotInput) -> dict:
    out: dict = {}
    out["clusterArn"] = value["cluster_arn"]
    out["snapshotName"] = value["snapshot_name"]
    if "tags" in value:
        import capo_docdb_elastic.types.tag_map

        out["tags"] = capo_docdb_elastic.types.tag_map._serialize_json(value["tags"])
    return out
