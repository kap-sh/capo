"""Generated from Smithy shape ``com.amazonaws.customerprofiles#AdditionalSearchKey``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.name
    import capo_customer_profiles.types.request_value_list


class AdditionalSearchKey(TypedDict, closed=True):
    key_name: "capo_customer_profiles.types.name.name"
    """<p>A searchable identifier of a customer profile.</p>"""
    values: "capo_customer_profiles.types.request_value_list.requestValueList"
    """<p>A list of key values.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AdditionalSearchKey) -> dict:
    out: dict = {}
    out["KeyName"] = value["key_name"]
    import capo_customer_profiles.types.request_value_list

    out["Values"] = capo_customer_profiles.types.request_value_list._serialize_json(
        value["values"]
    )
    return out
