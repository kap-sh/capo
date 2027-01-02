"""Generated from Smithy shape ``com.amazonaws.batch#UpdateQuotaShareResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.string


class UpdateQuotaShareResponse(TypedDict, closed=True):
    quota_share_name: NotRequired["capo_batch.types.string.String"]
    """<p>The name of the quota share.</p>"""
    quota_share_arn: NotRequired["capo_batch.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the quota share.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateQuotaShareResponse:
    out: UpdateQuotaShareResponse = {}  # type: ignore[typeddict-item]
    if data.get("quotaShareName") is not None:
        out["quota_share_name"] = data["quotaShareName"]
    if data.get("quotaShareArn") is not None:
        out["quota_share_arn"] = data["quotaShareArn"]
    return out
