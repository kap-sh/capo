"""Generated from Smithy shape ``com.amazonaws.continuum#CreateIntegrationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_continuum.types.integration_arn
    import capo_continuum.types.integration_id
    import capo_continuum.types.kms_key_id
    import capo_continuum.types.tag_map


class CreateIntegrationOutput(TypedDict, closed=True):
    integration_id: "capo_continuum.types.integration_id.IntegrationId"
    """<p>Unique identifier of a Continuum integration.</p>"""
    integration_arn: "capo_continuum.types.integration_arn.IntegrationArn"
    """<p>ARN of a Continuum integration, of the form <code>arn:{partition}:continuum:{region}:{account}:integrations/{integrationId}</code>.</p>"""
    created_at: "datetime.datetime"
    """<p>The timestamp when the resource was created.</p>"""
    kms_key_id: NotRequired["capo_continuum.types.kms_key_id.KmsKeyId"]
    """<p>Identifies a customer managed KMS key. On create, accepts a key ID, key ARN, alias name, or alias ARN. On read, the service returns the resolved key ARN.</p>"""
    tags: NotRequired["capo_continuum.types.tag_map.TagMap"]
    """<p>The tags on a resource, as a map of tag keys to tag values. A resource carries at most 50 tags of your own, plus up to 3 <code>aws:cloudformation:</code> tags when a CloudFormation stack creates it.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateIntegrationOutput) -> dict:
    out: dict = {}
    out["integrationId"] = value["integration_id"]
    out["integrationArn"] = value["integration_arn"]
    import capo_continuum._protocol.serialize

    out["createdAt"] = capo_continuum._protocol.serialize.fmt_date_time(
        value["created_at"]
    )
    if "kms_key_id" in value:
        out["kmsKeyId"] = value["kms_key_id"]
    if "tags" in value:
        import capo_continuum.types.tag_map

        out["tags"] = capo_continuum.types.tag_map.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> CreateIntegrationOutput:
    out: CreateIntegrationOutput = {}  # type: ignore[typeddict-item]
    if data.get("integrationId") is not None:
        out["integration_id"] = data["integrationId"]
    else:
        out["integration_id"] = ""
    if data.get("integrationArn") is not None:
        out["integration_arn"] = data["integrationArn"]
    else:
        out["integration_arn"] = ""
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("kmsKeyId") is not None:
        out["kms_key_id"] = data["kmsKeyId"]
    if data.get("tags") is not None:
        import capo_continuum.types.tag_map

        out["tags"] = capo_continuum.types.tag_map.deserialize_json(data["tags"])
    return out
