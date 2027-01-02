"""Generated from Smithy shape ``com.amazonaws.drs#DescribeLaunchConfigurationTemplatesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.launch_configuration_template_i_ds
    import capo_drs.types.max_results_type
    import capo_drs.types.pagination_token


class DescribeLaunchConfigurationTemplatesRequest(TypedDict, closed=True):
    launch_configuration_template_i_ds: NotRequired[
        "capo_drs.types.launch_configuration_template_i_ds.LaunchConfigurationTemplateIDs"
    ]
    """<p>Request to filter Launch Configuration Templates list by Launch Configuration Template ID.</p>"""
    max_results: NotRequired["capo_drs.types.max_results_type.MaxResultsType"]
    """<p>Maximum results to be returned in DescribeLaunchConfigurationTemplates.</p>"""
    next_token: NotRequired["capo_drs.types.pagination_token.PaginationToken"]
    """<p>The token of the next Launch Configuration Template to retrieve.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeLaunchConfigurationTemplatesRequest) -> dict:
    out: dict = {}
    if "launch_configuration_template_i_ds" in value:
        import capo_drs.types.launch_configuration_template_i_ds

        out["launchConfigurationTemplateIDs"] = (
            capo_drs.types.launch_configuration_template_i_ds._serialize_json(
                value["launch_configuration_template_i_ds"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
