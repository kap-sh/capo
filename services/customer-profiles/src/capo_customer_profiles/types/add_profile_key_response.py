"""Generated from Smithy shape ``com.amazonaws.customerprofiles#AddProfileKeyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.name
    import capo_customer_profiles.types.request_value_list


class AddProfileKeyResponse(TypedDict, closed=True):
    key_name: NotRequired["capo_customer_profiles.types.name.name"]
    """<p>A searchable identifier of a customer profile.</p>"""
    values: NotRequired[
        "capo_customer_profiles.types.request_value_list.requestValueList"
    ]
    """<p>A list of key values.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AddProfileKeyResponse:
    out: AddProfileKeyResponse = {}  # type: ignore[typeddict-item]
    if data.get("KeyName") is not None:
        out["key_name"] = data["KeyName"]
    if data.get("Values") is not None:
        import capo_customer_profiles.types.request_value_list

        out["values"] = (
            capo_customer_profiles.types.request_value_list._deserialize_json(
                data["Values"]
            )
        )
    return out
