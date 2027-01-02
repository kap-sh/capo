"""Generated from Smithy shape ``com.amazonaws.rds#DeleteDBProxyEndpointRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.db_proxy_endpoint_name


class DeleteDBProxyEndpointRequest(TypedDict, closed=True):
    db_proxy_endpoint_name: NotRequired[
        "capo_rds.types.db_proxy_endpoint_name.DBProxyEndpointName"
    ]
    """<p>The name of the DB proxy endpoint to delete.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteDBProxyEndpointRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "db_proxy_endpoint_name" in value:
        pairs.append(
            (f"{key_prefix}DBProxyEndpointName", str(value["db_proxy_endpoint_name"]))
        )
