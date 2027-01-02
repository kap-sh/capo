"""Generated from Smithy shape ``com.amazonaws.billing#StringSearch``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_billing.types.search_option
    import capo_billing.types.search_value


class StringSearch(TypedDict, closed=True):
    search_option: "capo_billing.types.search_option.SearchOption"
    """<p> The type of search operation to perform on the string value. Determines how the search value is matched against the target field. </p>"""
    search_value: "capo_billing.types.search_value.SearchValue"
    """<p> The string value to use in the search operation. This value is compared against the target field using the specified search option. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: StringSearch) -> dict:
    out: dict = {}
    import capo_billing.types.search_option

    out["searchOption"] = capo_billing.types.search_option._serialize_aws_json_1_0(
        value["search_option"]
    )
    out["searchValue"] = value["search_value"]
    return out
