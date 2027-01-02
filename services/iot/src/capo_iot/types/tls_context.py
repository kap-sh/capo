"""Generated from Smithy shape ``com.amazonaws.iot#TlsContext``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.server_name


class TlsContext(TypedDict, closed=True):
    server_name: NotRequired["capo_iot.types.server_name.ServerName"]
    """<p>The value of the <code>serverName</code> key in a TLS authorization request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TlsContext) -> dict:
    out: dict = {}
    if "server_name" in value:
        out["serverName"] = value["server_name"]
    return out
