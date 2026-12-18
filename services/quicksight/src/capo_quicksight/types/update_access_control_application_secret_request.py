"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateAccessControlApplicationSecretRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.aws_region_list
    import capo_quicksight.types.regional_secret_manager_arn_map
    import capo_quicksight.types.short_restrictive_resource_id


class UpdateAccessControlApplicationSecretRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the Quick Sight account.</p>"""
    application_id: (
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    )
    """<p>The ID of the access control application.</p>"""
    client_secret_id: (
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    )
    """<p>The ID of the client secret.</p>"""
    update_regional_secret_manager_arns: NotRequired[
        "capo_quicksight.types.regional_secret_manager_arn_map.RegionalSecretManagerArnMap"
    ]
    """<p>The Region ARNs to add or replace. The Region in each ARN must match its key.</p>"""
    remove_regional_secret_manager_arns: NotRequired[
        "capo_quicksight.types.aws_region_list.AwsRegionList"
    ]
    """<p>The Regions whose ARNs to remove. You can't remove the last remaining Region. To remove it, delete the client secret instead.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateAccessControlApplicationSecretRequest) -> dict:
    out: dict = {}
    if "update_regional_secret_manager_arns" in value:
        import capo_quicksight.types.regional_secret_manager_arn_map

        out["UpdateRegionalSecretManagerArns"] = (
            capo_quicksight.types.regional_secret_manager_arn_map.serialize_json(
                value["update_regional_secret_manager_arns"]
            )
        )
    if "remove_regional_secret_manager_arns" in value:
        import capo_quicksight.types.aws_region_list

        out["RemoveRegionalSecretManagerArns"] = (
            capo_quicksight.types.aws_region_list.serialize_json(
                value["remove_regional_secret_manager_arns"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateAccessControlApplicationSecretRequest:
    out: UpdateAccessControlApplicationSecretRequest = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    else:
        out["application_id"] = ""
    if data.get("ClientSecretId") is not None:
        out["client_secret_id"] = data["ClientSecretId"]
    else:
        out["client_secret_id"] = ""
    if data.get("UpdateRegionalSecretManagerArns") is not None:
        import capo_quicksight.types.regional_secret_manager_arn_map

        out["update_regional_secret_manager_arns"] = (
            capo_quicksight.types.regional_secret_manager_arn_map.deserialize_json(
                data["UpdateRegionalSecretManagerArns"]
            )
        )
    if data.get("RemoveRegionalSecretManagerArns") is not None:
        import capo_quicksight.types.aws_region_list

        out["remove_regional_secret_manager_arns"] = (
            capo_quicksight.types.aws_region_list.deserialize_json(
                data["RemoveRegionalSecretManagerArns"]
            )
        )
    return out
