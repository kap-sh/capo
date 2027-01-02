"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterGroupPendingModifiedValues``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.string


class DBClusterGroupPendingModifiedValues(TypedDict, closed=True):
    engine_version: NotRequired["capo_rds.types.string.String"]
    """<p>The engine version that the member DB clusters of the DB cluster group will be upgraded to.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBClusterGroupPendingModifiedValues:
    out: DBClusterGroupPendingModifiedValues = {}  # type: ignore[typeddict-item]
    child_engine_version = el.find("EngineVersion")
    if child_engine_version is not None:
        out["engine_version"] = str(child_engine_version.text or "")
    return out
