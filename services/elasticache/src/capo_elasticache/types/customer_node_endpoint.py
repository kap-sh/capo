"""Generated from Smithy shape ``com.amazonaws.elasticache#CustomerNodeEndpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.integer_optional
    import capo_elasticache.types.string


class CustomerNodeEndpoint(TypedDict, closed=True):
    address: NotRequired["capo_elasticache.types.string.String"]
    """<p>The address of the node endpoint</p>"""
    port: NotRequired["capo_elasticache.types.integer_optional.IntegerOptional"]
    """<p>The port of the node endpoint</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CustomerNodeEndpoint, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "address" in value:
        pairs.append((f"{key_prefix}Address", str(value["address"])))
    if "port" in value:
        pairs.append((f"{key_prefix}Port", str(value["port"])))
