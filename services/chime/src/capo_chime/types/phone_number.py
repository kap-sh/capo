"""Generated from Smithy shape ``com.amazonaws.chime#PhoneNumber``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime.types.alpha2_country_code
    import capo_chime.types.calling_name
    import capo_chime.types.calling_name_status
    import capo_chime.types.e164_phone_number
    import capo_chime.types.iso8601_timestamp
    import capo_chime.types.phone_number_association_list
    import capo_chime.types.phone_number_capabilities
    import capo_chime.types.phone_number_product_type
    import capo_chime.types.phone_number_status
    import capo_chime.types.phone_number_type
    import capo_chime.types.string


class PhoneNumber(TypedDict, closed=True):
    phone_number_id: NotRequired["capo_chime.types.string.String"]
    """<p>The phone number ID.</p>"""
    e164_phone_number: NotRequired["capo_chime.types.e164_phone_number.E164PhoneNumber"]
    """<p>The phone number, in E.164 format.</p>"""
    country: NotRequired["capo_chime.types.alpha2_country_code.Alpha2CountryCode"]
    """<p>The phone number country. Format: ISO 3166-1 alpha-2.</p>"""
    type: NotRequired["capo_chime.types.phone_number_type.PhoneNumberType"]
    """<p>The phone number type.</p>"""
    product_type: NotRequired[
        "capo_chime.types.phone_number_product_type.PhoneNumberProductType"
    ]
    """<p>The phone number product type.</p>"""
    status: NotRequired["capo_chime.types.phone_number_status.PhoneNumberStatus"]
    """<p>The phone number status.</p>"""
    capabilities: NotRequired[
        "capo_chime.types.phone_number_capabilities.PhoneNumberCapabilities"
    ]
    """<p>The phone number capabilities.</p>"""
    associations: NotRequired[
        "capo_chime.types.phone_number_association_list.PhoneNumberAssociationList"
    ]
    """<p>The phone number associations.</p>"""
    calling_name: NotRequired["capo_chime.types.calling_name.CallingName"]
    """<p>The outbound calling name associated with the phone number.</p>"""
    calling_name_status: NotRequired[
        "capo_chime.types.calling_name_status.CallingNameStatus"
    ]
    """<p>The outbound calling name status.</p>"""
    created_timestamp: NotRequired[
        "capo_chime.types.iso8601_timestamp.Iso8601Timestamp"
    ]
    """<p>The phone number creation timestamp, in ISO 8601 format.</p>"""
    updated_timestamp: NotRequired[
        "capo_chime.types.iso8601_timestamp.Iso8601Timestamp"
    ]
    """<p>The updated phone number timestamp, in ISO 8601 format.</p>"""
    deletion_timestamp: NotRequired[
        "capo_chime.types.iso8601_timestamp.Iso8601Timestamp"
    ]
    """<p>The deleted phone number timestamp, in ISO 8601 format.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PhoneNumber:
    out: PhoneNumber = {}  # type: ignore[typeddict-item]
    if data.get("PhoneNumberId") is not None:
        out["phone_number_id"] = data["PhoneNumberId"]
    if data.get("E164PhoneNumber") is not None:
        out["e164_phone_number"] = data["E164PhoneNumber"]
    if data.get("Country") is not None:
        out["country"] = data["Country"]
    if data.get("Type") is not None:
        import capo_chime.types.phone_number_type

        out["type"] = capo_chime.types.phone_number_type._deserialize_json(data["Type"])
    if data.get("ProductType") is not None:
        import capo_chime.types.phone_number_product_type

        out["product_type"] = (
            capo_chime.types.phone_number_product_type._deserialize_json(
                data["ProductType"]
            )
        )
    if data.get("Status") is not None:
        import capo_chime.types.phone_number_status

        out["status"] = capo_chime.types.phone_number_status._deserialize_json(
            data["Status"]
        )
    if data.get("Capabilities") is not None:
        import capo_chime.types.phone_number_capabilities

        out["capabilities"] = (
            capo_chime.types.phone_number_capabilities._deserialize_json(
                data["Capabilities"]
            )
        )
    if data.get("Associations") is not None:
        import capo_chime.types.phone_number_association_list

        out["associations"] = (
            capo_chime.types.phone_number_association_list._deserialize_json(
                data["Associations"]
            )
        )
    if data.get("CallingName") is not None:
        out["calling_name"] = data["CallingName"]
    if data.get("CallingNameStatus") is not None:
        import capo_chime.types.calling_name_status

        out["calling_name_status"] = (
            capo_chime.types.calling_name_status._deserialize_json(
                data["CallingNameStatus"]
            )
        )
    if data.get("CreatedTimestamp") is not None:
        import capo_chime.types.iso8601_timestamp

        out["created_timestamp"] = capo_chime.types.iso8601_timestamp._deserialize_json(
            data["CreatedTimestamp"]
        )
    if data.get("UpdatedTimestamp") is not None:
        import capo_chime.types.iso8601_timestamp

        out["updated_timestamp"] = capo_chime.types.iso8601_timestamp._deserialize_json(
            data["UpdatedTimestamp"]
        )
    if data.get("DeletionTimestamp") is not None:
        import capo_chime.types.iso8601_timestamp

        out["deletion_timestamp"] = (
            capo_chime.types.iso8601_timestamp._deserialize_json(
                data["DeletionTimestamp"]
            )
        )
    return out


def _redact_sensitive(value: PhoneNumber) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "e164_phone_number" in value:
        out["e164_phone_number"] = "*** Sensitive Data Redacted ***"
    if "calling_name" in value:
        out["calling_name"] = "*** Sensitive Data Redacted ***"
    return out
