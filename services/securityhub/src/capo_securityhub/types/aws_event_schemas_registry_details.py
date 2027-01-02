"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEventSchemasRegistryDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsEventSchemasRegistryDetails(TypedDict, closed=True):
    description: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> A description of the registry to be created. </p>"""
    registry_arn: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The Amazon Resource Name (ARN) of the registry. </p>"""
    registry_name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The name of the schema registry. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEventSchemasRegistryDetails) -> dict:
    out: dict = {}
    if "description" in value:
        out["Description"] = value["description"]
    if "registry_arn" in value:
        out["RegistryArn"] = value["registry_arn"]
    if "registry_name" in value:
        out["RegistryName"] = value["registry_name"]
    return out


def _deserialize_json(data: dict) -> AwsEventSchemasRegistryDetails:
    out: AwsEventSchemasRegistryDetails = {}  # type: ignore[typeddict-item]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("RegistryArn") is not None:
        out["registry_arn"] = data["RegistryArn"]
    if data.get("RegistryName") is not None:
        out["registry_name"] = data["RegistryName"]
    return out
