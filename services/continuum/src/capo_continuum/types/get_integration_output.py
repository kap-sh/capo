"""Generated from Smithy shape ``com.amazonaws.continuum#GetIntegrationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_continuum.types.integration_arn
    import capo_continuum.types.integration_id
    import capo_continuum.types.integration_name
    import capo_continuum.types.integration_type
    import capo_continuum.types.kms_key_id
    import capo_continuum.types.provider_details
    import capo_continuum.types.tag_map


class GetIntegrationOutput(TypedDict, closed=True):
    integration_id: "capo_continuum.types.integration_id.IntegrationId"
    """<p>The identifier of the integration.</p>"""
    integration_arn: "capo_continuum.types.integration_arn.IntegrationArn"
    """<p>The Amazon Resource Name (ARN) of the integration.</p>"""
    name: "capo_continuum.types.integration_name.IntegrationName"
    """<p>The name of the resource.</p>"""
    integration_type: "capo_continuum.types.integration_type.IntegrationType"
    """<p>The immutable provider type for the integration.</p>"""
    provider_details: "capo_continuum.types.provider_details.ProviderDetails"
    """<p>Provider-specific details for an integration. Only one member will be present.</p>"""
    created_at: "datetime.datetime"
    """<p>The timestamp when the resource was created.</p>"""
    updated_at: "datetime.datetime"
    """<p>The timestamp when the resource was last updated.</p>"""
    kms_key_id: NotRequired["capo_continuum.types.kms_key_id.KmsKeyId"]
    """<p>Identifies a customer managed KMS key. On create, accepts a key ID, key ARN, alias name, or alias ARN. On read, the service returns the resolved key ARN.</p>"""
    tags: NotRequired["capo_continuum.types.tag_map.TagMap"]
    """<p>The tags on a resource, as a map of tag keys to tag values. A resource carries at most 50 tags of your own, plus up to 3 <code>aws:cloudformation:</code> tags when a CloudFormation stack creates it.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetIntegrationOutput) -> dict:
    out: dict = {}
    out["integrationId"] = value["integration_id"]
    out["integrationArn"] = value["integration_arn"]
    out["name"] = value["name"]
    import capo_continuum.types.integration_type

    out["integrationType"] = capo_continuum.types.integration_type.serialize_json(
        value["integration_type"]
    )
    import capo_continuum.types.provider_details

    out["providerDetails"] = capo_continuum.types.provider_details.serialize_json(
        value["provider_details"]
    )
    import capo_continuum._protocol.serialize

    out["createdAt"] = capo_continuum._protocol.serialize.fmt_date_time(
        value["created_at"]
    )
    import capo_continuum._protocol.serialize

    out["updatedAt"] = capo_continuum._protocol.serialize.fmt_date_time(
        value["updated_at"]
    )
    if "kms_key_id" in value:
        out["kmsKeyId"] = value["kms_key_id"]
    if "tags" in value:
        import capo_continuum.types.tag_map

        out["tags"] = capo_continuum.types.tag_map.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> GetIntegrationOutput:
    out: GetIntegrationOutput = {}  # type: ignore[typeddict-item]
    if data.get("integrationId") is not None:
        out["integration_id"] = data["integrationId"]
    else:
        out["integration_id"] = ""
    if data.get("integrationArn") is not None:
        out["integration_arn"] = data["integrationArn"]
    else:
        out["integration_arn"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("integrationType") is not None:
        import capo_continuum.types.integration_type

        out["integration_type"] = (
            capo_continuum.types.integration_type.deserialize_json(
                data["integrationType"]
            )
        )
    else:
        import typing

        out["integration_type"] = typing.cast(
            "capo_continuum.types.integration_type.IntegrationType", ""
        )
    if data.get("providerDetails") is not None:
        import capo_continuum.types.provider_details

        out["provider_details"] = (
            capo_continuum.types.provider_details.deserialize_json(
                data["providerDetails"]
            )
        )
    else:
        out["provider_details"] = {"$unknown": {"name": ""}}
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import datetime

        out["updated_at"] = datetime.datetime.fromisoformat(
            data["updatedAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("kmsKeyId") is not None:
        out["kms_key_id"] = data["kmsKeyId"]
    if data.get("tags") is not None:
        import capo_continuum.types.tag_map

        out["tags"] = capo_continuum.types.tag_map.deserialize_json(data["tags"])
    return out
