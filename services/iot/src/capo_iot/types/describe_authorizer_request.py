"""Generated from Smithy shape ``com.amazonaws.iot#DescribeAuthorizerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.authorizer_name


class DescribeAuthorizerRequest(TypedDict, closed=True):
    authorizer_name: "capo_iot.types.authorizer_name.AuthorizerName"
    """<p>The name of the authorizer to describe.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeAuthorizerRequest) -> dict:
    out: dict = {}
    return out
