"""Generated from Smithy shape ``com.amazonaws.docdbelastic#GetClusterOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_docdb_elastic.errors import DeserializationError

if TYPE_CHECKING:
    import capo_docdb_elastic.types.cluster


class GetClusterOutput(TypedDict, closed=True):
    cluster: "capo_docdb_elastic.types.cluster.Cluster"
    """<p>Returns information about a specific elastic cluster.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetClusterOutput:
    out: GetClusterOutput = {}  # type: ignore[typeddict-item]
    if data.get("cluster") is not None:
        import capo_docdb_elastic.types.cluster

        out["cluster"] = capo_docdb_elastic.types.cluster._deserialize_json(
            data["cluster"]
        )
    else:
        raise DeserializationError("GetClusterOutput.cluster required")
    return out
