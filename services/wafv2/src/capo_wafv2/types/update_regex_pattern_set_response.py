"""Generated from Smithy shape ``com.amazonaws.wafv2#UpdateRegexPatternSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.lock_token


class UpdateRegexPatternSetResponse(TypedDict, closed=True):
    next_lock_token: NotRequired["capo_wafv2.types.lock_token.LockToken"]
    """<p>A token used for optimistic locking. WAF returns this token to your <code>update</code> requests. You use <code>NextLockToken</code> in the same manner as you use <code>LockToken</code>. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateRegexPatternSetResponse:
    out: UpdateRegexPatternSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextLockToken") is not None:
        out["next_lock_token"] = data["NextLockToken"]
    return out
