"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#S3SourceConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.s3_bucket_owner_account_id


class S3SourceConfiguration(TypedDict, closed=True):
    bucket_owner_account_id: NotRequired[
        "capo_agent_registry_control.types.s3_bucket_owner_account_id.S3BucketOwnerAccountId"
    ]
    """<p>The ID of the Amazon Web Services account that owns the source bucket. The registry checks that the bucket belongs to this account each time it reads the source. If you omit it for a source that uses an IAM role, the registry expects the bucket to be in the role's account. If you omit it for a source that has no credential provider, which the registry reads as a public object, the request fails with a <code>ValidationException</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: S3SourceConfiguration) -> dict:
    out: dict = {}
    if "bucket_owner_account_id" in value:
        out["bucketOwnerAccountId"] = value["bucket_owner_account_id"]
    return out


def _deserialize_json(data: dict) -> S3SourceConfiguration:
    out: S3SourceConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("bucketOwnerAccountId") is not None:
        out["bucket_owner_account_id"] = data["bucketOwnerAccountId"]
    return out
