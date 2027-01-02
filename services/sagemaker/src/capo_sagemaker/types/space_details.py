"""Generated from Smithy shape ``com.amazonaws.sagemaker#SpaceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.creation_time
    import capo_sagemaker.types.domain_id
    import capo_sagemaker.types.last_modified_time
    import capo_sagemaker.types.non_empty_string64
    import capo_sagemaker.types.ownership_settings_summary
    import capo_sagemaker.types.space_name
    import capo_sagemaker.types.space_settings_summary
    import capo_sagemaker.types.space_sharing_settings_summary
    import capo_sagemaker.types.space_status


class SpaceDetails(TypedDict, closed=True):
    domain_id: NotRequired["capo_sagemaker.types.domain_id.DomainId"]
    """<p>The ID of the associated domain.</p>"""
    space_name: NotRequired["capo_sagemaker.types.space_name.SpaceName"]
    """<p>The name of the space.</p>"""
    status: NotRequired["capo_sagemaker.types.space_status.SpaceStatus"]
    """<p>The status.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.creation_time.CreationTime"]
    """<p>The creation time.</p>"""
    last_modified_time: NotRequired[
        "capo_sagemaker.types.last_modified_time.LastModifiedTime"
    ]
    """<p>The last modified time.</p>"""
    space_settings_summary: NotRequired[
        "capo_sagemaker.types.space_settings_summary.SpaceSettingsSummary"
    ]
    """<p>Specifies summary information about the space settings.</p>"""
    space_sharing_settings_summary: NotRequired[
        "capo_sagemaker.types.space_sharing_settings_summary.SpaceSharingSettingsSummary"
    ]
    """<p>Specifies summary information about the space sharing settings.</p>"""
    ownership_settings_summary: NotRequired[
        "capo_sagemaker.types.ownership_settings_summary.OwnershipSettingsSummary"
    ]
    """<p>Specifies summary information about the ownership settings.</p>"""
    space_display_name: NotRequired[
        "capo_sagemaker.types.non_empty_string64.NonEmptyString64"
    ]
    """<p>The name of the space that appears in the Studio UI.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SpaceDetails:
    out: SpaceDetails = {}  # type: ignore[typeddict-item]
    if data.get("DomainId") is not None:
        out["domain_id"] = data["DomainId"]
    if data.get("SpaceName") is not None:
        out["space_name"] = data["SpaceName"]
    if data.get("Status") is not None:
        import capo_sagemaker.types.space_status

        out["status"] = capo_sagemaker.types.space_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.creation_time

        out["creation_time"] = (
            capo_sagemaker.types.creation_time._deserialize_aws_json_1_1(
                data["CreationTime"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.last_modified_time

        out["last_modified_time"] = (
            capo_sagemaker.types.last_modified_time._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("SpaceSettingsSummary") is not None:
        import capo_sagemaker.types.space_settings_summary

        out["space_settings_summary"] = (
            capo_sagemaker.types.space_settings_summary._deserialize_aws_json_1_1(
                data["SpaceSettingsSummary"]
            )
        )
    if data.get("SpaceSharingSettingsSummary") is not None:
        import capo_sagemaker.types.space_sharing_settings_summary

        out["space_sharing_settings_summary"] = (
            capo_sagemaker.types.space_sharing_settings_summary._deserialize_aws_json_1_1(
                data["SpaceSharingSettingsSummary"]
            )
        )
    if data.get("OwnershipSettingsSummary") is not None:
        import capo_sagemaker.types.ownership_settings_summary

        out["ownership_settings_summary"] = (
            capo_sagemaker.types.ownership_settings_summary._deserialize_aws_json_1_1(
                data["OwnershipSettingsSummary"]
            )
        )
    if data.get("SpaceDisplayName") is not None:
        out["space_display_name"] = data["SpaceDisplayName"]
    return out
