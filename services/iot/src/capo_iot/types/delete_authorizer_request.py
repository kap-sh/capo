"""Generated from Smithy shape ``com.amazonaws.iot#DeleteAuthorizerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.authorizer_name


class DeleteAuthorizerRequest(TypedDict, closed=True):
    authorizer_name: "capo_iot.types.authorizer_name.AuthorizerName"
    """<p>The name of the authorizer to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteAuthorizerRequest) -> dict:
    out: dict = {}
    return out
