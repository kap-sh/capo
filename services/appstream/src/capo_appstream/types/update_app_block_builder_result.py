"""Generated from Smithy shape ``com.amazonaws.appstream#UpdateAppBlockBuilderResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.app_block_builder


class UpdateAppBlockBuilderResult(TypedDict, closed=True):
    app_block_builder: NotRequired[
        "capo_appstream.types.app_block_builder.AppBlockBuilder"
    ]
    """<p>The app block builder.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateAppBlockBuilderResult:
    out: UpdateAppBlockBuilderResult = {}  # type: ignore[typeddict-item]
    if data.get("AppBlockBuilder") is not None:
        import capo_appstream.types.app_block_builder

        out["app_block_builder"] = (
            capo_appstream.types.app_block_builder._deserialize_aws_json_1_1(
                data["AppBlockBuilder"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> UpdateAppBlockBuilderResult:
    out: UpdateAppBlockBuilderResult = {}  # type: ignore[typeddict-item]
    if data.get("AppBlockBuilder") is not None:
        import capo_appstream.types.app_block_builder

        out["app_block_builder"] = (
            capo_appstream.types.app_block_builder._deserialize_cbor(
                data["AppBlockBuilder"]
            )
        )
    return out
