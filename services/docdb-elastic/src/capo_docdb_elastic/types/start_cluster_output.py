"""Generated from Smithy shape ``com.amazonaws.docdbelastic#StartClusterOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_docdb_elastic.errors import DeserializationError

if TYPE_CHECKING:
    import capo_docdb_elastic.types.cluster


class StartClusterOutput(TypedDict, closed=True):
    cluster: "capo_docdb_elastic.types.cluster.Cluster"


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartClusterOutput:
    out: StartClusterOutput = {}  # type: ignore[typeddict-item]
    if data.get("cluster") is not None:
        import capo_docdb_elastic.types.cluster

        out["cluster"] = capo_docdb_elastic.types.cluster._deserialize_json(
            data["cluster"]
        )
    else:
        raise DeserializationError("StartClusterOutput.cluster required")
    return out
