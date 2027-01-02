"""Generated from Smithy shape ``com.amazonaws.snowball#ListCompatibleImagesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_snowball.types.compatible_image_list
    import capo_snowball.types.string


class ListCompatibleImagesResult(TypedDict, closed=True):
    compatible_images: NotRequired[
        "capo_snowball.types.compatible_image_list.CompatibleImageList"
    ]
    """<p>A JSON-formatted object that describes a compatible AMI, including the ID and name for a Snow device AMI.</p>"""
    next_token: NotRequired["capo_snowball.types.string.String"]
    """<p>Because HTTP requests are stateless, this is the starting point for your next list of returned images.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListCompatibleImagesResult:
    out: ListCompatibleImagesResult = {}  # type: ignore[typeddict-item]
    if data.get("CompatibleImages") is not None:
        import capo_snowball.types.compatible_image_list

        out["compatible_images"] = (
            capo_snowball.types.compatible_image_list._deserialize_aws_json_1_1(
                data["CompatibleImages"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListCompatibleImagesResult:
    out: ListCompatibleImagesResult = {}  # type: ignore[typeddict-item]
    if data.get("CompatibleImages") is not None:
        import capo_snowball.types.compatible_image_list

        out["compatible_images"] = (
            capo_snowball.types.compatible_image_list._deserialize_cbor(
                data["CompatibleImages"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
