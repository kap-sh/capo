"""Generated from Smithy shape ``com.amazonaws.inspector2#ClusterForImageFilterCriteria``."""

from typing_extensions import TypedDict


class ClusterForImageFilterCriteria(TypedDict, closed=True):
    resource_id: "str"
    """<p>The resource Id to be used in the filter criteria.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ClusterForImageFilterCriteria) -> dict:
    out: dict = {}
    out["resourceId"] = value["resource_id"]
    return out
