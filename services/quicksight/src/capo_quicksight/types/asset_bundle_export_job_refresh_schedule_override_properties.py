"""Generated from Smithy shape ``com.amazonaws.quicksight#AssetBundleExportJobRefreshScheduleOverrideProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.asset_bundle_export_job_refresh_schedule_property_to_override_list


class AssetBundleExportJobRefreshScheduleOverrideProperties(TypedDict, closed=True):
    arn: "capo_quicksight.types.arn.Arn"
    """<p>The ARN of the specific <code>RefreshSchedule</code> resource whose override properties are configured in this structure.</p>"""
    properties: "capo_quicksight.types.asset_bundle_export_job_refresh_schedule_property_to_override_list.AssetBundleExportJobRefreshSchedulePropertyToOverrideList"
    """<p>A list of <code>RefreshSchedule</code> resource properties to generate variables for in the returned CloudFormation template.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: AssetBundleExportJobRefreshScheduleOverrideProperties,
) -> dict:
    out: dict = {}
    out["Arn"] = value["arn"]
    import capo_quicksight.types.asset_bundle_export_job_refresh_schedule_property_to_override_list

    out["Properties"] = (
        capo_quicksight.types.asset_bundle_export_job_refresh_schedule_property_to_override_list._serialize_json(
            value["properties"]
        )
    )
    return out


def _deserialize_json(
    data: dict,
) -> AssetBundleExportJobRefreshScheduleOverrideProperties:
    out: AssetBundleExportJobRefreshScheduleOverrideProperties = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("Properties") is not None:
        import capo_quicksight.types.asset_bundle_export_job_refresh_schedule_property_to_override_list

        out["properties"] = (
            capo_quicksight.types.asset_bundle_export_job_refresh_schedule_property_to_override_list._deserialize_json(
                data["Properties"]
            )
        )
    else:
        out["properties"] = []
    return out
