"""Generated from Smithy shape ``com.amazonaws.s3vectors#GetVectorBucketPolicyOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3vectors.types.vector_bucket_policy


class GetVectorBucketPolicyOutput(TypedDict, closed=True):
    policy: NotRequired["capo_s3vectors.types.vector_bucket_policy.VectorBucketPolicy"]
    """<p>The <code>JSON</code> that defines the policy.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetVectorBucketPolicyOutput:
    out: GetVectorBucketPolicyOutput = {}  # type: ignore[typeddict-item]
    if data.get("policy") is not None:
        out["policy"] = data["policy"]
    return out
