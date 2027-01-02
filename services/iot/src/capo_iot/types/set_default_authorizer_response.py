"""Generated from Smithy shape ``com.amazonaws.iot#SetDefaultAuthorizerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.authorizer_arn
    import capo_iot.types.authorizer_name


class SetDefaultAuthorizerResponse(TypedDict, closed=True):
    authorizer_name: NotRequired["capo_iot.types.authorizer_name.AuthorizerName"]
    """<p>The authorizer name.</p>"""
    authorizer_arn: NotRequired["capo_iot.types.authorizer_arn.AuthorizerArn"]
    """<p>The authorizer ARN.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SetDefaultAuthorizerResponse:
    out: SetDefaultAuthorizerResponse = {}  # type: ignore[typeddict-item]
    if data.get("authorizerName") is not None:
        out["authorizer_name"] = data["authorizerName"]
    if data.get("authorizerArn") is not None:
        out["authorizer_arn"] = data["authorizerArn"]
    return out
