"""Generated from Smithy shape ``com.amazonaws.customerprofiles#CalculatedAttributeValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.display_name
    import capo_customer_profiles.types.string1_to255
    import capo_customer_profiles.types.timestamp
    import capo_customer_profiles.types.type_name
    import capo_customer_profiles.types.uuid


class CalculatedAttributeValue(TypedDict, closed=True):
    calculated_attribute_name: NotRequired[
        "capo_customer_profiles.types.type_name.typeName"
    ]
    """<p>The unique name of the calculated attribute.</p>"""
    display_name: NotRequired["capo_customer_profiles.types.display_name.displayName"]
    """<p>The display name of the calculated attribute.</p>"""
    is_data_partial: NotRequired[
        "capo_customer_profiles.types.string1_to255.string1To255"
    ]
    """<p>Indicates whether the calculated attribute's value is based on partial data. If the data is partial, it is set to true.</p>"""
    profile_id: NotRequired["capo_customer_profiles.types.uuid.uuid"]
    """<p>The profile id belonging to this calculated attribute value.</p>"""
    value: NotRequired["capo_customer_profiles.types.string1_to255.string1To255"]
    """<p>The value of the calculated attribute.</p>"""
    last_object_timestamp: NotRequired[
        "capo_customer_profiles.types.timestamp.timestamp"
    ]
    """<p>The timestamp of the newest object included in the calculated attribute calculation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CalculatedAttributeValue:
    out: CalculatedAttributeValue = {}  # type: ignore[typeddict-item]
    if data.get("CalculatedAttributeName") is not None:
        out["calculated_attribute_name"] = data["CalculatedAttributeName"]
    if data.get("DisplayName") is not None:
        out["display_name"] = data["DisplayName"]
    if data.get("IsDataPartial") is not None:
        out["is_data_partial"] = data["IsDataPartial"]
    if data.get("ProfileId") is not None:
        out["profile_id"] = data["ProfileId"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    if data.get("LastObjectTimestamp") is not None:
        import capo_customer_profiles.types.timestamp

        out["last_object_timestamp"] = (
            capo_customer_profiles.types.timestamp._deserialize_json(
                data["LastObjectTimestamp"]
            )
        )
    return out
