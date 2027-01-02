"""Generated from Smithy shape ``com.amazonaws.licensemanager#ListLicenseConversionTasksRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.box_integer
    import capo_license_manager.types.filters
    import capo_license_manager.types.string


class ListLicenseConversionTasksRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_license_manager.types.string.String"]
    """<p>Token for the next set of results.</p>"""
    max_results: NotRequired["capo_license_manager.types.box_integer.BoxInteger"]
    """<p>Maximum number of results to return in a single call.</p>"""
    filters: NotRequired["capo_license_manager.types.filters.Filters"]
    """<p> Filters to scope the results. Valid filters are <code>ResourceArns</code> and <code>Status</code>. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListLicenseConversionTasksRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "filters" in value:
        import capo_license_manager.types.filters

        out["Filters"] = capo_license_manager.types.filters._serialize_aws_json_1_1(
            value["filters"]
        )
    return out
