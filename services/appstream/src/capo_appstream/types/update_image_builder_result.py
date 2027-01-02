"""Generated from Smithy shape ``com.amazonaws.appstream#UpdateImageBuilderResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.image_builder


class UpdateImageBuilderResult(TypedDict, closed=True):
    image_builder: NotRequired["capo_appstream.types.image_builder.ImageBuilder"]
    """<p>Information about the image builder.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateImageBuilderResult:
    out: UpdateImageBuilderResult = {}  # type: ignore[typeddict-item]
    if data.get("ImageBuilder") is not None:
        import capo_appstream.types.image_builder

        out["image_builder"] = (
            capo_appstream.types.image_builder._deserialize_aws_json_1_1(
                data["ImageBuilder"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> UpdateImageBuilderResult:
    out: UpdateImageBuilderResult = {}  # type: ignore[typeddict-item]
    if data.get("ImageBuilder") is not None:
        import capo_appstream.types.image_builder

        out["image_builder"] = capo_appstream.types.image_builder._deserialize_cbor(
            data["ImageBuilder"]
        )
    return out
