"""Generated from Smithy shape ``com.amazonaws.licensemanager#ListTokensRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.filter_list
    import capo_license_manager.types.max_size100
    import capo_license_manager.types.string
    import capo_license_manager.types.string_list


class ListTokensRequest(TypedDict, closed=True):
    token_ids: NotRequired["capo_license_manager.types.string_list.StringList"]
    """<p>Token IDs.</p>"""
    filters: NotRequired["capo_license_manager.types.filter_list.FilterList"]
    """<p>Filters to scope the results. The following filter is supported:</p> <ul> <li> <p> <code>LicenseArns</code> </p> </li> </ul>"""
    next_token: NotRequired["capo_license_manager.types.string.String"]
    """<p>Token for the next set of results.</p>"""
    max_results: NotRequired["capo_license_manager.types.max_size100.MaxSize100"]
    """<p>Maximum number of results to return in a single call.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListTokensRequest) -> dict:
    out: dict = {}
    if "token_ids" in value:
        import capo_license_manager.types.string_list

        out["TokenIds"] = (
            capo_license_manager.types.string_list._serialize_aws_json_1_1(
                value["token_ids"]
            )
        )
    if "filters" in value:
        import capo_license_manager.types.filter_list

        out["Filters"] = capo_license_manager.types.filter_list._serialize_aws_json_1_1(
            value["filters"]
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
