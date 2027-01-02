"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#CutoverRequestOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.cutover_target


class CutoverRequestOptions(TypedDict, closed=True):
    target: "capo_elasticsearch_service.types.cutover_target.CutoverTarget"
    """<p>The cluster to cut over to. <code>ClonedCluster</code> makes the cloned cluster serve the domain. <code>PrimaryCluster</code> keeps the primary cluster and ends the upgrade.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CutoverRequestOptions) -> dict:
    out: dict = {}
    import capo_elasticsearch_service.types.cutover_target

    out["Target"] = capo_elasticsearch_service.types.cutover_target._serialize_json(
        value["target"]
    )
    return out
