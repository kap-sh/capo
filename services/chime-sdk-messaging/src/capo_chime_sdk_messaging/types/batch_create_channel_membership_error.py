"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#BatchCreateChannelMembershipError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_messaging.types.chime_arn
    import capo_chime_sdk_messaging.types.error_code
    import capo_chime_sdk_messaging.types.string


class BatchCreateChannelMembershipError(TypedDict, closed=True):
    member_arn: NotRequired["capo_chime_sdk_messaging.types.chime_arn.ChimeArn"]
    """<p>The <code>AppInstanceUserArn</code> of the member that the service couldn't add.</p>"""
    error_code: NotRequired["capo_chime_sdk_messaging.types.error_code.ErrorCode"]
    """<p>The error code.</p>"""
    error_message: NotRequired["capo_chime_sdk_messaging.types.string.String"]
    """<p>The error message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchCreateChannelMembershipError:
    out: BatchCreateChannelMembershipError = {}  # type: ignore[typeddict-item]
    if data.get("MemberArn") is not None:
        out["member_arn"] = data["MemberArn"]
    if data.get("ErrorCode") is not None:
        import capo_chime_sdk_messaging.types.error_code

        out["error_code"] = capo_chime_sdk_messaging.types.error_code._deserialize_json(
            data["ErrorCode"]
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
