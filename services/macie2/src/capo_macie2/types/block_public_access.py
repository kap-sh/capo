"""Generated from Smithy shape ``com.amazonaws.macie2#BlockPublicAccess``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__boolean


class BlockPublicAccess(TypedDict, closed=True):
    block_public_acls: NotRequired["capo_macie2.types.__boolean.__boolean"]
    """<p>Specifies whether Amazon S3 blocks public access control lists (ACLs) for the bucket and objects in the bucket.</p>"""
    block_public_policy: NotRequired["capo_macie2.types.__boolean.__boolean"]
    """<p>Specifies whether Amazon S3 blocks public bucket policies for the bucket.</p>"""
    ignore_public_acls: NotRequired["capo_macie2.types.__boolean.__boolean"]
    """<p>Specifies whether Amazon S3 ignores public ACLs for the bucket and objects in the bucket.</p>"""
    restrict_public_buckets: NotRequired["capo_macie2.types.__boolean.__boolean"]
    """<p>Specifies whether Amazon S3 restricts public bucket policies for the bucket.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BlockPublicAccess:
    out: BlockPublicAccess = {}  # type: ignore[typeddict-item]
    if data.get("blockPublicAcls") is not None:
        out["block_public_acls"] = data["blockPublicAcls"]
    if data.get("blockPublicPolicy") is not None:
        out["block_public_policy"] = data["blockPublicPolicy"]
    if data.get("ignorePublicAcls") is not None:
        out["ignore_public_acls"] = data["ignorePublicAcls"]
    if data.get("restrictPublicBuckets") is not None:
        out["restrict_public_buckets"] = data["restrictPublicBuckets"]
    return out
