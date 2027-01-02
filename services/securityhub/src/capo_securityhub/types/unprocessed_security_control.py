"""Generated from Smithy shape ``com.amazonaws.securityhub#UnprocessedSecurityControl``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.unprocessed_error_code


class UnprocessedSecurityControl(TypedDict, closed=True):
    security_control_id: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p> The control (identified with <code>SecurityControlId</code>, <code>SecurityControlArn</code>, or a mix of both parameters) for which a response couldn't be returned. </p>"""
    error_code: NotRequired[
        "capo_securityhub.types.unprocessed_error_code.UnprocessedErrorCode"
    ]
    """<p> The error code for the unprocessed security control. The <code>NOT_FOUND</code> value has been deprecated and replaced by the <code>RESOURCE_NOT_FOUND</code> value. </p>"""
    error_reason: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The reason why the security control was unprocessed. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UnprocessedSecurityControl:
    out: UnprocessedSecurityControl = {}  # type: ignore[typeddict-item]
    if data.get("SecurityControlId") is not None:
        out["security_control_id"] = data["SecurityControlId"]
    if data.get("ErrorCode") is not None:
        import capo_securityhub.types.unprocessed_error_code

        out["error_code"] = (
            capo_securityhub.types.unprocessed_error_code._deserialize_json(
                data["ErrorCode"]
            )
        )
    if data.get("ErrorReason") is not None:
        out["error_reason"] = data["ErrorReason"]
    return out
