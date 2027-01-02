"""Generated from Smithy shape ``com.amazonaws.docdbelastic#CreateClusterOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_docdb_elastic.errors import DeserializationError

if TYPE_CHECKING:
    import capo_docdb_elastic.types.cluster


class CreateClusterOutput(TypedDict, closed=True):
    cluster: "capo_docdb_elastic.types.cluster.Cluster"
    """<p>The new elastic cluster that has been created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateClusterOutput:
    out: CreateClusterOutput = {}  # type: ignore[typeddict-item]
    if data.get("cluster") is not None:
        import capo_docdb_elastic.types.cluster

        out["cluster"] = capo_docdb_elastic.types.cluster._deserialize_json(
            data["cluster"]
        )
    else:
        raise DeserializationError("CreateClusterOutput.cluster required")
    return out
