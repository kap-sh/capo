"""Generated from Smithy shape ``com.amazonaws.healthlake#DataTransformationProfileVersionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_healthlake.types.change_description
    import capo_healthlake.types.date_time
    import capo_healthlake.types.profile_id_string
    import capo_healthlake.types.profile_name_string
    import capo_healthlake.types.profile_version
    import capo_healthlake.types.source_format
    import capo_healthlake.types.target_format


class DataTransformationProfileVersionSummary(TypedDict, closed=True):
    profile_id: "capo_healthlake.types.profile_id_string.ProfileIdString"
    """<p>The unique identifier of the profile.</p>"""
    version: "capo_healthlake.types.profile_version.ProfileVersion"
    """<p>The version number.</p>"""
    source_format: "capo_healthlake.types.source_format.SourceFormat"
    """<p>The source data format that this profile converts from.</p>"""
    target_format: "capo_healthlake.types.target_format.TargetFormat"
    """<p>The target output format of the profile.</p>"""
    profile_name: NotRequired[
        "capo_healthlake.types.profile_name_string.ProfileNameString"
    ]
    """<p>The name of the profile.</p>"""
    change_description: NotRequired[
        "capo_healthlake.types.change_description.ChangeDescription"
    ]
    """<p>A description of what changed in this version.</p>"""
    last_updated_at: NotRequired["capo_healthlake.types.date_time.DateTime"]
    """<p>The timestamp when this version was last updated.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DataTransformationProfileVersionSummary:
    out: DataTransformationProfileVersionSummary = {}  # type: ignore[typeddict-item]
    if data.get("ProfileId") is not None:
        out["profile_id"] = data["ProfileId"]
    else:
        out["profile_id"] = ""
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    else:
        out["version"] = 0
    if data.get("SourceFormat") is not None:
        import capo_healthlake.types.source_format

        out["source_format"] = (
            capo_healthlake.types.source_format._deserialize_aws_json_1_0(
                data["SourceFormat"]
            )
        )
    else:
        import typing

        out["source_format"] = typing.cast(
            "capo_healthlake.types.source_format.SourceFormat", ""
        )
    if data.get("TargetFormat") is not None:
        import capo_healthlake.types.target_format

        out["target_format"] = (
            capo_healthlake.types.target_format._deserialize_aws_json_1_0(
                data["TargetFormat"]
            )
        )
    else:
        import typing

        out["target_format"] = typing.cast(
            "capo_healthlake.types.target_format.TargetFormat", ""
        )
    if data.get("ProfileName") is not None:
        out["profile_name"] = data["ProfileName"]
    if data.get("ChangeDescription") is not None:
        out["change_description"] = data["ChangeDescription"]
    if data.get("LastUpdatedAt") is not None:
        import capo_healthlake.types.date_time

        out["last_updated_at"] = (
            capo_healthlake.types.date_time._deserialize_aws_json_1_0(
                data["LastUpdatedAt"]
            )
        )
    return out
