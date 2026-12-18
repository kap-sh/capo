"""Generated from Smithy shape ``com.amazonaws.customerprofiles#UpdateDomainReplicaDefinitionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.aws_region
    import capo_customer_profiles.types.name
    import capo_customer_profiles.types.sqs_queue_url


class UpdateDomainReplicaDefinitionRequest(TypedDict, closed=True):
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the domain.</p>"""
    region: "capo_customer_profiles.types.aws_region.awsRegion"
    """<p>The replica Region of the definition to update.</p>"""
    dead_letter_queue_url: "capo_customer_profiles.types.sqs_queue_url.sqsQueueUrl"
    """<p>The URL of the SQS dead letter queue in the replica Region, which is used for reporting errors associated with ingesting data from third party applications. To remove the dead letter queue, specify an empty string.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateDomainReplicaDefinitionRequest) -> dict:
    out: dict = {}
    out["DeadLetterQueueUrl"] = value["dead_letter_queue_url"]
    return out


def deserialize_json(data: dict) -> UpdateDomainReplicaDefinitionRequest:
    out: UpdateDomainReplicaDefinitionRequest = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    else:
        out["domain_name"] = ""
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    else:
        out["region"] = ""
    if data.get("DeadLetterQueueUrl") is not None:
        out["dead_letter_queue_url"] = data["DeadLetterQueueUrl"]
    else:
        out["dead_letter_queue_url"] = ""
    return out
