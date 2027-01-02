"""Generated from Smithy shape ``com.amazonaws.appstream#AppBlockBuilderAppBlockAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.app_block_arn
    import capo_appstream.types.name


class AppBlockBuilderAppBlockAssociation(TypedDict, closed=True):
    app_block_arn: NotRequired["capo_appstream.types.app_block_arn.AppBlockArn"]
    """<p>The ARN of the app block.</p>"""
    app_block_builder_name: NotRequired["capo_appstream.types.name.Name"]
    """<p>The name of the app block builder.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AppBlockBuilderAppBlockAssociation:
    out: AppBlockBuilderAppBlockAssociation = {}  # type: ignore[typeddict-item]
    if data.get("AppBlockArn") is not None:
        out["app_block_arn"] = data["AppBlockArn"]
    if data.get("AppBlockBuilderName") is not None:
        out["app_block_builder_name"] = data["AppBlockBuilderName"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AppBlockBuilderAppBlockAssociation:
    out: AppBlockBuilderAppBlockAssociation = {}  # type: ignore[typeddict-item]
    if data.get("AppBlockArn") is not None:
        out["app_block_arn"] = data["AppBlockArn"]
    if data.get("AppBlockBuilderName") is not None:
        out["app_block_builder_name"] = data["AppBlockBuilderName"]
    return out
