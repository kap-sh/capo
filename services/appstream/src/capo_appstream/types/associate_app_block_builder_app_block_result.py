"""Generated from Smithy shape ``com.amazonaws.appstream#AssociateAppBlockBuilderAppBlockResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.app_block_builder_app_block_association


class AssociateAppBlockBuilderAppBlockResult(TypedDict, closed=True):
    app_block_builder_app_block_association: NotRequired[
        "capo_appstream.types.app_block_builder_app_block_association.AppBlockBuilderAppBlockAssociation"
    ]
    """<p>The list of app block builders associated with app blocks.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AssociateAppBlockBuilderAppBlockResult:
    out: AssociateAppBlockBuilderAppBlockResult = {}  # type: ignore[typeddict-item]
    if data.get("AppBlockBuilderAppBlockAssociation") is not None:
        import capo_appstream.types.app_block_builder_app_block_association

        out["app_block_builder_app_block_association"] = (
            capo_appstream.types.app_block_builder_app_block_association._deserialize_aws_json_1_1(
                data["AppBlockBuilderAppBlockAssociation"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AssociateAppBlockBuilderAppBlockResult:
    out: AssociateAppBlockBuilderAppBlockResult = {}  # type: ignore[typeddict-item]
    if data.get("AppBlockBuilderAppBlockAssociation") is not None:
        import capo_appstream.types.app_block_builder_app_block_association

        out["app_block_builder_app_block_association"] = (
            capo_appstream.types.app_block_builder_app_block_association._deserialize_cbor(
                data["AppBlockBuilderAppBlockAssociation"]
            )
        )
    return out
