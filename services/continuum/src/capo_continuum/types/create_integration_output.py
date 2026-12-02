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
    """Unique identifier of the created integration."""
    integration_arn: "capo_continuum.types.integration_arn.IntegrationArn"
    """ARN of the created integration."""
    created_at: "datetime.datetime"
    """Time at which the integration was created."""
    kms_key_id: NotRequired["capo_continuum.types.kms_key_id.KmsKeyId"]
    """Identifier of the customer managed KMS key, in key ARN form, resolved from the request's kmsKeyId. As in KMS responses, the key ID is returned as the key ARN. Present only when the request supplied kmsKeyId."""
    tags: NotRequired["capo_continuum.types.tag_map.TagMap"]
    """The tags on the integration."""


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
