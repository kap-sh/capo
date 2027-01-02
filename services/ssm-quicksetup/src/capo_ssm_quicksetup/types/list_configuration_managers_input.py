"""Generated from Smithy shape ``com.amazonaws.ssmquicksetup#ListConfigurationManagersInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_quicksetup.types.filters_list


class ListConfigurationManagersInput(TypedDict, closed=True):
    starting_token: NotRequired["str"]
    """<p>The token to use when requesting a specific set of items from a list.</p>"""
    max_items: NotRequired["int"]
    """<p>Specifies the maximum number of configuration managers that are returned by the request.</p>"""
    filters: NotRequired["capo_ssm_quicksetup.types.filters_list.FiltersList"]
    """<p>Filters the results returned by the request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListConfigurationManagersInput) -> dict:
    out: dict = {}
    if "starting_token" in value:
        out["StartingToken"] = value["starting_token"]
    if "max_items" in value:
        out["MaxItems"] = value["max_items"]
    if "filters" in value:
        import capo_ssm_quicksetup.types.filters_list

        out["Filters"] = capo_ssm_quicksetup.types.filters_list._serialize_json(
            value["filters"]
        )
    return out
