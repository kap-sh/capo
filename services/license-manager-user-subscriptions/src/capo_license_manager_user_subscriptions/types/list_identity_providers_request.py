"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#ListIdentityProvidersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager_user_subscriptions.types.box_integer
    import capo_license_manager_user_subscriptions.types.filter_list


class ListIdentityProvidersRequest(TypedDict, closed=True):
    max_results: NotRequired[
        "capo_license_manager_user_subscriptions.types.box_integer.BoxInteger"
    ]
    """<p>The maximum number of results to return from a single request.</p>"""
    filters: NotRequired[
        "capo_license_manager_user_subscriptions.types.filter_list.FilterList"
    ]
    """<p>You can use the following filters to streamline results:</p> <ul> <li> <p>Product</p> </li> <li> <p>DirectoryId</p> </li> </ul>"""
    next_token: NotRequired["str"]
    """<p>A token to specify where to start paginating. This is the nextToken from a previously truncated response.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListIdentityProvidersRequest) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "filters" in value:
        import capo_license_manager_user_subscriptions.types.filter_list

        out["Filters"] = (
            capo_license_manager_user_subscriptions.types.filter_list._serialize_json(
                value["filters"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
