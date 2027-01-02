"""Generated from Smithy shape ``com.amazonaws.appstream#AppBlockBuilderStateChangeReason``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.app_block_builder_state_change_reason_code
    import capo_appstream.types.string


class AppBlockBuilderStateChangeReason(TypedDict, closed=True):
    code: NotRequired[
        "capo_appstream.types.app_block_builder_state_change_reason_code.AppBlockBuilderStateChangeReasonCode"
    ]
    """<p>The state change reason code.</p>"""
    message: NotRequired["capo_appstream.types.string.String"]
    """<p>The state change reason message.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AppBlockBuilderStateChangeReason:
    out: AppBlockBuilderStateChangeReason = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        import capo_appstream.types.app_block_builder_state_change_reason_code

        out["code"] = (
            capo_appstream.types.app_block_builder_state_change_reason_code._deserialize_aws_json_1_1(
                data["Code"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AppBlockBuilderStateChangeReason:
    out: AppBlockBuilderStateChangeReason = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        import capo_appstream.types.app_block_builder_state_change_reason_code

        out["code"] = (
            capo_appstream.types.app_block_builder_state_change_reason_code._deserialize_cbor(
                data["Code"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
