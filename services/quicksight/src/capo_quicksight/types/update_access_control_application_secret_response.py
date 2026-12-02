"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateAccessControlApplicationSecretResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_quicksight.types.regional_secret_manager_arn_map
    import capo_quicksight.types.short_restrictive_resource_id
    import capo_quicksight.types.status_code2


class UpdateAccessControlApplicationSecretResponse(TypedDict, closed=True):
    status: "capo_quicksight.types.status_code2.StatusCode2"
    """<p>The HTTP status of the request.</p>"""
    request_id: "str"
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    client_secret_id: (
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    )
    """<p>The ID of the client secret.</p>"""
    updated_at: "datetime.datetime"
    """<p>The time when the client secret was updated.</p>"""
    regional_secret_manager_arns: "capo_quicksight.types.regional_secret_manager_arn_map.RegionalSecretManagerArnMap"
    """<p>The Region ARNs of the client secret after the update.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateAccessControlApplicationSecretResponse) -> dict:
    out: dict = {}
    out["RequestId"] = value["request_id"]
    out["ClientSecretId"] = value["client_secret_id"]
    import capo_quicksight.types._prelude.timestamp

    out["UpdatedAt"] = capo_quicksight.types._prelude.timestamp.serialize_json(
        value["updated_at"]
    )
    import capo_quicksight.types.regional_secret_manager_arn_map

    out["RegionalSecretManagerArns"] = (
        capo_quicksight.types.regional_secret_manager_arn_map.serialize_json(
            value["regional_secret_manager_arns"]
        )
    )
    return out


def deserialize_json(data: dict) -> UpdateAccessControlApplicationSecretResponse:
    out: UpdateAccessControlApplicationSecretResponse = {}  # type: ignore[typeddict-item]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    else:
        out["request_id"] = ""
    if data.get("ClientSecretId") is not None:
        out["client_secret_id"] = data["ClientSecretId"]
    else:
        out["client_secret_id"] = ""
    if data.get("UpdatedAt") is not None:
        import capo_quicksight.types._prelude.timestamp

        out["updated_at"] = capo_quicksight.types._prelude.timestamp.deserialize_json(
            data["UpdatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("RegionalSecretManagerArns") is not None:
        import capo_quicksight.types.regional_secret_manager_arn_map

        out["regional_secret_manager_arns"] = (
            capo_quicksight.types.regional_secret_manager_arn_map.deserialize_json(
                data["RegionalSecretManagerArns"]
            )
        )
    else:
        out["regional_secret_manager_arns"] = {}
    return out
