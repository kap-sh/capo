"""Generated from Smithy shape ``com.amazonaws.sesv2#DeleteDedicatedIpPoolRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.pool_name


class DeleteDedicatedIpPoolRequest(TypedDict, closed=True):
    pool_name: "capo_sesv2.types.pool_name.PoolName"
    """<p>The name of the dedicated IP pool that you want to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteDedicatedIpPoolRequest) -> dict:
    out: dict = {}
    return out
