"""Generated from Smithy shape ``com.amazonaws.customerprofiles#MatchingResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.auto_merging
    import capo_customer_profiles.types.exporting_config
    import capo_customer_profiles.types.job_schedule
    import capo_customer_profiles.types.optional_boolean


class MatchingResponse(TypedDict, closed=True):
    enabled: NotRequired[
        "capo_customer_profiles.types.optional_boolean.optionalBoolean"
    ]
    """<p>The flag that enables the matching process of duplicate profiles.</p>"""
    job_schedule: NotRequired["capo_customer_profiles.types.job_schedule.JobSchedule"]
    """<p>The day and time when do you want to start the Identity Resolution Job every week.</p>"""
    auto_merging: NotRequired["capo_customer_profiles.types.auto_merging.AutoMerging"]
    """<p>Configuration information about the auto-merging process.</p>"""
    exporting_config: NotRequired[
        "capo_customer_profiles.types.exporting_config.ExportingConfig"
    ]
    """<p>Configuration information for exporting Identity Resolution results, for example, to an S3 bucket.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MatchingResponse:
    out: MatchingResponse = {}  # type: ignore[typeddict-item]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    if data.get("JobSchedule") is not None:
        import capo_customer_profiles.types.job_schedule

        out["job_schedule"] = (
            capo_customer_profiles.types.job_schedule._deserialize_json(
                data["JobSchedule"]
            )
        )
    if data.get("AutoMerging") is not None:
        import capo_customer_profiles.types.auto_merging

        out["auto_merging"] = (
            capo_customer_profiles.types.auto_merging._deserialize_json(
                data["AutoMerging"]
            )
        )
    if data.get("ExportingConfig") is not None:
        import capo_customer_profiles.types.exporting_config

        out["exporting_config"] = (
            capo_customer_profiles.types.exporting_config._deserialize_json(
                data["ExportingConfig"]
            )
        )
    return out
