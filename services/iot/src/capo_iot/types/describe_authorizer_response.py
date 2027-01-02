"""Generated from Smithy shape ``com.amazonaws.iot#DescribeAuthorizerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.authorizer_description


class DescribeAuthorizerResponse(TypedDict, closed=True):
    authorizer_description: NotRequired[
        "capo_iot.types.authorizer_description.AuthorizerDescription"
    ]
    """<p>The authorizer description.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeAuthorizerResponse:
    out: DescribeAuthorizerResponse = {}  # type: ignore[typeddict-item]
    if data.get("authorizerDescription") is not None:
        import capo_iot.types.authorizer_description

        out["authorizer_description"] = (
            capo_iot.types.authorizer_description._deserialize_json(
                data["authorizerDescription"]
            )
        )
    return out
