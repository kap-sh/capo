"""Generated from Smithy shape ``com.amazonaws.neptunegraph#ProvisionedGraphConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_neptune_graph.types.provisioned_memory


class ProvisionedGraphConfiguration(TypedDict, closed=True):
    memory: "capo_neptune_graph.types.provisioned_memory.ProvisionedMemory"
    """<p>The provisioned memory-optimized Neptune Capacity Units (m-NCUs) to use for the graph.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ProvisionedGraphConfiguration) -> dict:
    out: dict = {}
    out["memory"] = value["memory"]
    return out


def _deserialize_json(data: dict) -> ProvisionedGraphConfiguration:
    out: ProvisionedGraphConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("memory") is not None:
        out["memory"] = data["memory"]
    else:
        out["memory"] = 0
    return out
