"""Generated from Smithy shape ``com.amazonaws.batch#UpdateSchedulingPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.fairshare_policy
    import capo_batch.types.quota_share_policy
    import capo_batch.types.string


class UpdateSchedulingPolicyRequest(TypedDict, closed=True):
    arn: NotRequired["capo_batch.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the scheduling policy to update.</p>"""
    quota_share_policy: NotRequired[
        "capo_batch.types.quota_share_policy.QuotaSharePolicy"
    ]
    """<p>The quota share scheduling policy details. Once set during creation, a quotaSharePolicy cannot be removed or changed to a fairsharePolicy.</p>"""
    fairshare_policy: NotRequired["capo_batch.types.fairshare_policy.FairsharePolicy"]
    """<p>The fair-share policy scheduling details. Once set during creation, a fairsharePolicy cannot be removed or changed to a quotaSharePolicy.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateSchedulingPolicyRequest) -> dict:
    out: dict = {}
    if "arn" in value:
        out["arn"] = value["arn"]
    if "quota_share_policy" in value:
        import capo_batch.types.quota_share_policy

        out["quotaSharePolicy"] = capo_batch.types.quota_share_policy._serialize_json(
            value["quota_share_policy"]
        )
    if "fairshare_policy" in value:
        import capo_batch.types.fairshare_policy

        out["fairsharePolicy"] = capo_batch.types.fairshare_policy._serialize_json(
            value["fairshare_policy"]
        )
    return out
