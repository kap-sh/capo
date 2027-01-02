"""Generated from Smithy shape ``com.amazonaws.imagebuilder#GetMarketplaceResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.image_builder_arn
    import capo_imagebuilder.types.non_empty_string


class GetMarketplaceResourceResponse(TypedDict, closed=True):
    resource_arn: NotRequired[
        "capo_imagebuilder.types.image_builder_arn.ImageBuilderArn"
    ]
    """<p>The Amazon Resource Name (ARN) for the Amazon Web Services Marketplace resource that was requested.</p>"""
    url: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>A time-limited presigned URL for downloading the component artifact from Amazon S3.</p>"""
    data: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>Returns obfuscated data that contains the YAML content of the component.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMarketplaceResourceResponse:
    out: GetMarketplaceResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    if data.get("url") is not None:
        out["url"] = data["url"]
    if data.get("data") is not None:
        out["data"] = data["data"]
    return out
