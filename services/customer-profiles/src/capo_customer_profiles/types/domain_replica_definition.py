"""Generated from Smithy shape ``com.amazonaws.customerprofiles#DomainReplicaDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.aws_region
    import capo_customer_profiles.types.encryption_key
    import capo_customer_profiles.types.sqs_queue_url
    import capo_customer_profiles.types.timestamp


class DomainReplicaDefinition(TypedDict, closed=True):
    region: "capo_customer_profiles.types.aws_region.awsRegion"
    """<p>The Region that the domain is replicated to.</p>"""
    kms_key: "capo_customer_profiles.types.encryption_key.encryptionKey"
    """<p>The customer managed AWS Key Management Service key ARN in the replica Region that is used to encrypt the domain's data in the replica Region.</p>"""
    dead_letter_queue_url: NotRequired[
        "capo_customer_profiles.types.sqs_queue_url.sqsQueueUrl"
    ]
    """<p>The URL of the SQS dead letter queue in the replica Region, which is used for reporting errors associated with ingesting data from third party applications.</p>"""
    created_at: "capo_customer_profiles.types.timestamp.timestamp"
    """<p>The timestamp of when the replica definition was created.</p>"""
    last_updated_at: "capo_customer_profiles.types.timestamp.timestamp"
    """<p>The timestamp of when the replica definition was most recently updated.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DomainReplicaDefinition) -> dict:
    out: dict = {}
    out["Region"] = value["region"]
    out["KmsKey"] = value["kms_key"]
    if "dead_letter_queue_url" in value:
        out["DeadLetterQueueUrl"] = value["dead_letter_queue_url"]
    import capo_customer_profiles.types.timestamp

    out["CreatedAt"] = capo_customer_profiles.types.timestamp.serialize_json(
        value["created_at"]
    )
    import capo_customer_profiles.types.timestamp

    out["LastUpdatedAt"] = capo_customer_profiles.types.timestamp.serialize_json(
        value["last_updated_at"]
    )
    return out


def deserialize_json(data: dict) -> DomainReplicaDefinition:
    out: DomainReplicaDefinition = {}  # type: ignore[typeddict-item]
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    else:
        out["region"] = ""
    if data.get("KmsKey") is not None:
        out["kms_key"] = data["KmsKey"]
    else:
        out["kms_key"] = ""
    if data.get("DeadLetterQueueUrl") is not None:
        out["dead_letter_queue_url"] = data["DeadLetterQueueUrl"]
    if data.get("CreatedAt") is not None:
        import capo_customer_profiles.types.timestamp

        out["created_at"] = capo_customer_profiles.types.timestamp.deserialize_json(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("LastUpdatedAt") is not None:
        import capo_customer_profiles.types.timestamp

        out["last_updated_at"] = (
            capo_customer_profiles.types.timestamp.deserialize_json(
                data["LastUpdatedAt"]
            )
        )
    else:
        import datetime

        out["last_updated_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out
