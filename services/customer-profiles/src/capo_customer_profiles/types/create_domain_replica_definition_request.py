"""Generated from Smithy shape ``com.amazonaws.customerprofiles#CreateDomainReplicaDefinitionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.aws_region
    import capo_customer_profiles.types.encryption_key
    import capo_customer_profiles.types.name
    import capo_customer_profiles.types.sqs_queue_url


class CreateDomainReplicaDefinitionRequest(TypedDict, closed=True):
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the domain.</p>"""
    region: "capo_customer_profiles.types.aws_region.awsRegion"
    """<p>The Region to replicate the domain to. If you call this API in US East (N. Virginia), this must be US West (Oregon), and the other way around.</p>"""
    kms_key: "capo_customer_profiles.types.encryption_key.encryptionKey"
    """<p>The customer managed AWS Key Management Service key ARN in the replica Region. Customer Profiles uses this key to encrypt the domain's data in the replica Region. You cannot change this value after the replica definition is created.</p>"""
    dead_letter_queue_url: NotRequired[
        "capo_customer_profiles.types.sqs_queue_url.sqsQueueUrl"
    ]
    """<p>The URL of the SQS dead letter queue in the replica Region, which is used for reporting errors associated with ingesting data from third party applications.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateDomainReplicaDefinitionRequest) -> dict:
    out: dict = {}
    out["Region"] = value["region"]
    out["KmsKey"] = value["kms_key"]
    if "dead_letter_queue_url" in value:
        out["DeadLetterQueueUrl"] = value["dead_letter_queue_url"]
    return out


def deserialize_json(data: dict) -> CreateDomainReplicaDefinitionRequest:
    out: CreateDomainReplicaDefinitionRequest = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    else:
        out["domain_name"] = ""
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
    return out
