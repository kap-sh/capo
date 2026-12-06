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
def serialize_query(
    value: DBClusterGroupPendingModifiedValues,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "engine_version" in value:
        pairs.append((f"{key_prefix}EngineVersion", str(value["engine_version"])))


def deserialize_query(el: Element) -> DBClusterGroupPendingModifiedValues:
    out: DBClusterGroupPendingModifiedValues = {}  # type: ignore[typeddict-item]
    child_engine_version = el.find("EngineVersion")
    if child_engine_version is not None:
        out["engine_version"] = str(child_engine_version.text or "")
    return out
