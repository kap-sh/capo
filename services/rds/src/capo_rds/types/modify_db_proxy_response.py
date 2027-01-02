"""Generated from Smithy shape ``com.amazonaws.rds#ModifyDBProxyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_proxy


class ModifyDBProxyResponse(TypedDict, closed=True):
    db_proxy: NotRequired["capo_rds.types.db_proxy.DBProxy"]
    """<p>The <code>DBProxy</code> object representing the new settings for the proxy.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ModifyDBProxyResponse:
    out: ModifyDBProxyResponse = {}  # type: ignore[typeddict-item]
    child_db_proxy = el.find("DBProxy")
    if child_db_proxy is not None:
        import capo_rds.types.db_proxy

        out["db_proxy"] = capo_rds.types.db_proxy._deserialize_query(child_db_proxy)
    return out
