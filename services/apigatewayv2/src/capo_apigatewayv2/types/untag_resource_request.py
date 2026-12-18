"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__list_of__string
    import capo_apigatewayv2.types.__string


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_apigatewayv2.types.__string.__string"
    """<p>The resource ARN for the tag.</p>"""
    tag_keys: NotRequired["capo_apigatewayv2.types.__list_of__string.__listOf__string"]
    """<p>The Tag keys to delete</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> UntagResourceRequest:
    out: UntagResourceRequest = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("TagKeys") is not None:
        import capo_apigatewayv2.types.__list_of__string

        out["tag_keys"] = capo_apigatewayv2.types.__list_of__string.deserialize_json(
            data["TagKeys"]
        )
    return out
