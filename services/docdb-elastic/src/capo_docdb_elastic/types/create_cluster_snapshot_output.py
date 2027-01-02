"""Generated from Smithy shape ``com.amazonaws.docdbelastic#CreateClusterSnapshotOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_docdb_elastic.errors import DeserializationError

if TYPE_CHECKING:
    import capo_docdb_elastic.types.cluster_snapshot


class CreateClusterSnapshotOutput(TypedDict, closed=True):
    snapshot: "capo_docdb_elastic.types.cluster_snapshot.ClusterSnapshot"
    """<p>Returns information about the new elastic cluster snapshot.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateClusterSnapshotOutput:
    out: CreateClusterSnapshotOutput = {}  # type: ignore[typeddict-item]
    if data.get("snapshot") is not None:
        import capo_docdb_elastic.types.cluster_snapshot

        out["snapshot"] = capo_docdb_elastic.types.cluster_snapshot._deserialize_json(
            data["snapshot"]
        )
    else:
        raise DeserializationError("CreateClusterSnapshotOutput.snapshot required")
    return out
