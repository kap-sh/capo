"""Generated from Smithy shape ``com.amazonaws.rds#ModifyDBProxyEndpointResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_proxy_endpoint


class ModifyDBProxyEndpointResponse(TypedDict, closed=True):
    db_proxy_endpoint: NotRequired["capo_rds.types.db_proxy_endpoint.DBProxyEndpoint"]
    """<p>The <code>DBProxyEndpoint</code> object representing the new settings for the DB proxy endpoint.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ModifyDBProxyEndpointResponse:
    out: ModifyDBProxyEndpointResponse = {}  # type: ignore[typeddict-item]
    child_db_proxy_endpoint = el.find("DBProxyEndpoint")
    if child_db_proxy_endpoint is not None:
        import capo_rds.types.db_proxy_endpoint

        out["db_proxy_endpoint"] = capo_rds.types.db_proxy_endpoint._deserialize_query(
            child_db_proxy_endpoint
        )
    return out
