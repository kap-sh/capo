"""Generated from Smithy shape ``com.amazonaws.kafka#VpcConnectionInfoServerless``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string
    import capo_kafka.types.__timestamp_iso8601
    import capo_kafka.types.user_identity


class VpcConnectionInfoServerless(TypedDict, closed=True):
    creation_time: NotRequired[
        "capo_kafka.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The time when Amazon MSK creates the VPC Connnection.</p>"""
    owner: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The owner of the VPC Connection.</p>"""
    user_identity: NotRequired["capo_kafka.types.user_identity.UserIdentity"]
    """<p>Description of the requester that calls the API operation.</p>"""
    vpc_connection_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the VPC connection.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VpcConnectionInfoServerless:
    out: VpcConnectionInfoServerless = {}  # type: ignore[typeddict-item]
    if data.get("creationTime") is not None:
        import capo_kafka.types.__timestamp_iso8601

        out["creation_time"] = capo_kafka.types.__timestamp_iso8601._deserialize_json(
            data["creationTime"]
        )
    if data.get("owner") is not None:
        out["owner"] = data["owner"]
    if data.get("userIdentity") is not None:
        import capo_kafka.types.user_identity

        out["user_identity"] = capo_kafka.types.user_identity._deserialize_json(
            data["userIdentity"]
        )
    if data.get("vpcConnectionArn") is not None:
        out["vpc_connection_arn"] = data["vpcConnectionArn"]
    return out
