"""Generated from Smithy shape ``com.amazonaws.iot#DescribeAuthorizerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.authorizer_name


class DescribeAuthorizerRequest(TypedDict, closed=True):
    authorizer_name: "capo_iot.types.authorizer_name.AuthorizerName"
    """<p>The name of the authorizer to describe.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeAuthorizerRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeAuthorizerRequest:
    out: DescribeAuthorizerRequest = {}  # type: ignore[typeddict-item]
    if data.get("authorizerName") is not None:
        out["authorizer_name"] = data["authorizerName"]
    else:
        out["authorizer_name"] = ""
    return out
