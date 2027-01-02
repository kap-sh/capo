"""Generated from Smithy shape ``com.amazonaws.drs#CreateLaunchConfigurationTemplateRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.arn
    import capo_drs.types.launch_disposition
    import capo_drs.types.licensing
    import capo_drs.types.recovery_mode
    import capo_drs.types.tags_map
    import capo_drs.types.target_instance_type_right_sizing_method


class CreateLaunchConfigurationTemplateRequest(TypedDict, closed=True):
    tags: NotRequired["capo_drs.types.tags_map.TagsMap"]
    """<p>Request to associate tags during creation of a Launch Configuration Template.</p>"""
    launch_disposition: NotRequired[
        "capo_drs.types.launch_disposition.LaunchDisposition"
    ]
    """<p>Launch disposition.</p>"""
    target_instance_type_right_sizing_method: NotRequired[
        "capo_drs.types.target_instance_type_right_sizing_method.TargetInstanceTypeRightSizingMethod"
    ]
    """<p>Target instance type right-sizing method.</p>"""
    copy_private_ip: NotRequired["bool"]
    """<p>Copy private IP.</p>"""
    copy_tags: NotRequired["bool"]
    """<p>Copy tags.</p>"""
    licensing: NotRequired["capo_drs.types.licensing.Licensing"]
    """<p>Licensing.</p>"""
    export_bucket_arn: NotRequired["capo_drs.types.arn.ARN"]
    """<p>S3 bucket ARN to export Source Network templates.</p>"""
    post_launch_enabled: NotRequired["bool"]
    """<p>Whether we want to activate post-launch actions.</p>"""
    launch_into_source_instance: NotRequired["bool"]
    """<p>DRS will set the 'launch into instance ID' of any source server when performing a drill, recovery or failback to the previous region or availability zone, using the instance ID of the source instance.</p>"""
    recovery_mode: NotRequired["capo_drs.types.recovery_mode.RecoveryMode"]
    """<p>Recovery mode.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateLaunchConfigurationTemplateRequest) -> dict:
    out: dict = {}
    if "tags" in value:
        import capo_drs.types.tags_map

        out["tags"] = capo_drs.types.tags_map._serialize_json(value["tags"])
    if "launch_disposition" in value:
        out["launchDisposition"] = value["launch_disposition"]
    if "target_instance_type_right_sizing_method" in value:
        out["targetInstanceTypeRightSizingMethod"] = value[
            "target_instance_type_right_sizing_method"
        ]
    if "copy_private_ip" in value:
        out["copyPrivateIp"] = value["copy_private_ip"]
    if "copy_tags" in value:
        out["copyTags"] = value["copy_tags"]
    if "licensing" in value:
        import capo_drs.types.licensing

        out["licensing"] = capo_drs.types.licensing._serialize_json(value["licensing"])
    if "export_bucket_arn" in value:
        out["exportBucketArn"] = value["export_bucket_arn"]
    if "post_launch_enabled" in value:
        out["postLaunchEnabled"] = value["post_launch_enabled"]
    if "launch_into_source_instance" in value:
        out["launchIntoSourceInstance"] = value["launch_into_source_instance"]
    if "recovery_mode" in value:
        out["recoveryMode"] = value["recovery_mode"]
    return out


def _redact_sensitive(
    value: CreateLaunchConfigurationTemplateRequest,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tags" in value:
        out["tags"] = "*** Sensitive Data Redacted ***"
    return out
