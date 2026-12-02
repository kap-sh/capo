"""Generated from Smithy shape ``com.amazonaws.quicksight#ExternalIdpConfidentialClientSecret``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_quicksight.types.access_control_application_description
    import capo_quicksight.types.regional_secret_manager_arn_map
    import capo_quicksight.types.short_restrictive_resource_id


class ExternalIdpConfidentialClientSecret(TypedDict, closed=True):
    client_secret_id: (
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    )
    """<p>The ID of the client secret.</p>"""
    regional_secret_manager_arns: NotRequired[
        "capo_quicksight.types.regional_secret_manager_arn_map.RegionalSecretManagerArnMap"
    ]
    """<p>The ARN of the Amazon Web Services Secrets Manager secret that holds the client secret, for each Region.</p>"""
    created_at: "datetime.datetime"
    """<p>The time when the client secret was created.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The time when the secret's Region ARNs were last updated. This value is present only after you call <code>UpdateAccessControlApplicationSecret</code>.</p>"""
    description: NotRequired[
        "capo_quicksight.types.access_control_application_description.AccessControlApplicationDescription"
    ]
    """<p>The description of the client secret.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ExternalIdpConfidentialClientSecret) -> dict:
    out: dict = {}
    out["ClientSecretId"] = value["client_secret_id"]
    if "regional_secret_manager_arns" in value:
        import capo_quicksight.types.regional_secret_manager_arn_map

        out["RegionalSecretManagerArns"] = (
            capo_quicksight.types.regional_secret_manager_arn_map.serialize_json(
                value["regional_secret_manager_arns"]
            )
        )
    import capo_quicksight.types._prelude.timestamp

    out["CreatedAt"] = capo_quicksight.types._prelude.timestamp.serialize_json(
        value["created_at"]
    )
    if "updated_at" in value:
        import capo_quicksight.types._prelude.timestamp

        out["UpdatedAt"] = capo_quicksight.types._prelude.timestamp.serialize_json(
            value["updated_at"]
        )
    if "description" in value:
        out["Description"] = value["description"]
    return out


def deserialize_json(data: dict) -> ExternalIdpConfidentialClientSecret:
    out: ExternalIdpConfidentialClientSecret = {}  # type: ignore[typeddict-item]
    if data.get("ClientSecretId") is not None:
        out["client_secret_id"] = data["ClientSecretId"]
    else:
        out["client_secret_id"] = ""
    if data.get("RegionalSecretManagerArns") is not None:
        import capo_quicksight.types.regional_secret_manager_arn_map

        out["regional_secret_manager_arns"] = (
            capo_quicksight.types.regional_secret_manager_arn_map.deserialize_json(
                data["RegionalSecretManagerArns"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_quicksight.types._prelude.timestamp

        out["created_at"] = capo_quicksight.types._prelude.timestamp.deserialize_json(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("UpdatedAt") is not None:
        import capo_quicksight.types._prelude.timestamp

        out["updated_at"] = capo_quicksight.types._prelude.timestamp.deserialize_json(
            data["UpdatedAt"]
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    return out
