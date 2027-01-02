"""Generated from Smithy shape ``com.amazonaws.guardduty#BlockPublicAccess``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.boolean


class BlockPublicAccess(TypedDict, closed=True):
    ignore_public_acls: NotRequired["capo_guardduty.types.boolean.Boolean"]
    """<p>Indicates if S3 Block Public Access is set to <code>IgnorePublicAcls</code>.</p>"""
    restrict_public_buckets: NotRequired["capo_guardduty.types.boolean.Boolean"]
    """<p>Indicates if S3 Block Public Access is set to <code>RestrictPublicBuckets</code>.</p>"""
    block_public_acls: NotRequired["capo_guardduty.types.boolean.Boolean"]
    """<p>Indicates if S3 Block Public Access is set to <code>BlockPublicAcls</code>.</p>"""
    block_public_policy: NotRequired["capo_guardduty.types.boolean.Boolean"]
    """<p>Indicates if S3 Block Public Access is set to <code>BlockPublicPolicy</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BlockPublicAccess:
    out: BlockPublicAccess = {}  # type: ignore[typeddict-item]
    if data.get("ignorePublicAcls") is not None:
        out["ignore_public_acls"] = data["ignorePublicAcls"]
    if data.get("restrictPublicBuckets") is not None:
        out["restrict_public_buckets"] = data["restrictPublicBuckets"]
    if data.get("blockPublicAcls") is not None:
        out["block_public_acls"] = data["blockPublicAcls"]
    if data.get("blockPublicPolicy") is not None:
        out["block_public_policy"] = data["blockPublicPolicy"]
    return out
