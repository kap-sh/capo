"""Generated from Smithy shape ``com.amazonaws.docdb#DBEngineVersionMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_docdb._protocol.xml import Element

if TYPE_CHECKING:
    import capo_docdb.types.db_engine_version_list
    import capo_docdb.types.string


class DBEngineVersionMessage(TypedDict, closed=True):
    marker: NotRequired["capo_docdb.types.string.String"]
    """<p>An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code>.</p>"""
    db_engine_versions: NotRequired[
        "capo_docdb.types.db_engine_version_list.DBEngineVersionList"
    ]
    """<p>Detailed information about one or more engine versions.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBEngineVersionMessage:
    out: DBEngineVersionMessage = {}  # type: ignore[typeddict-item]
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    child_db_engine_versions = el.find("DBEngineVersions")
    if child_db_engine_versions is not None:
        import capo_docdb.types.db_engine_version_list

        out["db_engine_versions"] = (
            capo_docdb.types.db_engine_version_list._deserialize_query(
                child_db_engine_versions
            )
        )
    return out
