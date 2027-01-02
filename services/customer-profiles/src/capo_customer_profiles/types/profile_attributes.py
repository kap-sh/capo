"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ProfileAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.address_dimension
    import capo_customer_profiles.types.custom_attributes
    import capo_customer_profiles.types.date_dimension
    import capo_customer_profiles.types.extra_length_value_profile_dimension
    import capo_customer_profiles.types.profile_dimension
    import capo_customer_profiles.types.profile_type_dimension


class ProfileAttributes(TypedDict, closed=True):
    account_number: NotRequired[
        "capo_customer_profiles.types.profile_dimension.ProfileDimension"
    ]
    """<p>A field to describe values to segment on within account number.</p>"""
    additional_information: NotRequired[
        "capo_customer_profiles.types.extra_length_value_profile_dimension.ExtraLengthValueProfileDimension"
    ]
    """<p>A field to describe values to segment on within additional information.</p>"""
    first_name: NotRequired[
        "capo_customer_profiles.types.profile_dimension.ProfileDimension"
    ]
    """<p>A field to describe values to segment on within first name.</p>"""
    last_name: NotRequired[
        "capo_customer_profiles.types.profile_dimension.ProfileDimension"
    ]
    """<p>A field to describe values to segment on within last name.</p>"""
    middle_name: NotRequired[
        "capo_customer_profiles.types.profile_dimension.ProfileDimension"
    ]
    """<p>A field to describe values to segment on within middle name.</p>"""
    gender_string: NotRequired[
        "capo_customer_profiles.types.profile_dimension.ProfileDimension"
    ]
    """<p>A field to describe values to segment on within genderString.</p>"""
    party_type_string: NotRequired[
        "capo_customer_profiles.types.profile_dimension.ProfileDimension"
    ]
    """<p>A field to describe values to segment on within partyTypeString.</p>"""
    birth_date: NotRequired["capo_customer_profiles.types.date_dimension.DateDimension"]
    """<p>A field to describe values to segment on within birthDate.</p>"""
    phone_number: NotRequired[
        "capo_customer_profiles.types.profile_dimension.ProfileDimension"
    ]
    """<p>A field to describe values to segment on within phone number.</p>"""
    business_name: NotRequired[
        "capo_customer_profiles.types.profile_dimension.ProfileDimension"
    ]
    """<p>A field to describe values to segment on within business name.</p>"""
    business_phone_number: NotRequired[
        "capo_customer_profiles.types.profile_dimension.ProfileDimension"
    ]
    """<p>A field to describe values to segment on within business phone number.</p>"""
    home_phone_number: NotRequired[
        "capo_customer_profiles.types.profile_dimension.ProfileDimension"
    ]
    """<p>A field to describe values to segment on within home phone number.</p>"""
    mobile_phone_number: NotRequired[
        "capo_customer_profiles.types.profile_dimension.ProfileDimension"
    ]
    """<p>A field to describe values to segment on within mobile phone number.</p>"""
    email_address: NotRequired[
        "capo_customer_profiles.types.profile_dimension.ProfileDimension"
    ]
    """<p>A field to describe values to segment on within email address.</p>"""
    personal_email_address: NotRequired[
        "capo_customer_profiles.types.profile_dimension.ProfileDimension"
    ]
    """<p>A field to describe values to segment on within personal email address.</p>"""
    business_email_address: NotRequired[
        "capo_customer_profiles.types.profile_dimension.ProfileDimension"
    ]
    """<p>A field to describe values to segment on within business email address.</p>"""
    address: NotRequired[
        "capo_customer_profiles.types.address_dimension.AddressDimension"
    ]
    """<p>A field to describe values to segment on within address.</p>"""
    shipping_address: NotRequired[
        "capo_customer_profiles.types.address_dimension.AddressDimension"
    ]
    """<p>A field to describe values to segment on within shipping address.</p>"""
    mailing_address: NotRequired[
        "capo_customer_profiles.types.address_dimension.AddressDimension"
    ]
    """<p>A field to describe values to segment on within mailing address.</p>"""
    billing_address: NotRequired[
        "capo_customer_profiles.types.address_dimension.AddressDimension"
    ]
    """<p>A field to describe values to segment on within billing address.</p>"""
    attributes: NotRequired[
        "capo_customer_profiles.types.custom_attributes.CustomAttributes"
    ]
    """<p>A field to describe values to segment on within attributes.</p>"""
    profile_type: NotRequired[
        "capo_customer_profiles.types.profile_type_dimension.ProfileTypeDimension"
    ]
    """<p>A field to describe values to segment on within profile type.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ProfileAttributes) -> dict:
    out: dict = {}
    if "account_number" in value:
        import capo_customer_profiles.types.profile_dimension

        out["AccountNumber"] = (
            capo_customer_profiles.types.profile_dimension._serialize_json(
                value["account_number"]
            )
        )
    if "additional_information" in value:
        import capo_customer_profiles.types.extra_length_value_profile_dimension

        out["AdditionalInformation"] = (
            capo_customer_profiles.types.extra_length_value_profile_dimension._serialize_json(
                value["additional_information"]
            )
        )
    if "first_name" in value:
        import capo_customer_profiles.types.profile_dimension

        out["FirstName"] = (
            capo_customer_profiles.types.profile_dimension._serialize_json(
                value["first_name"]
            )
        )
    if "last_name" in value:
        import capo_customer_profiles.types.profile_dimension

        out["LastName"] = (
            capo_customer_profiles.types.profile_dimension._serialize_json(
                value["last_name"]
            )
        )
    if "middle_name" in value:
        import capo_customer_profiles.types.profile_dimension

        out["MiddleName"] = (
            capo_customer_profiles.types.profile_dimension._serialize_json(
                value["middle_name"]
            )
        )
    if "gender_string" in value:
        import capo_customer_profiles.types.profile_dimension

        out["GenderString"] = (
            capo_customer_profiles.types.profile_dimension._serialize_json(
                value["gender_string"]
            )
        )
    if "party_type_string" in value:
        import capo_customer_profiles.types.profile_dimension

        out["PartyTypeString"] = (
            capo_customer_profiles.types.profile_dimension._serialize_json(
                value["party_type_string"]
            )
        )
    if "birth_date" in value:
        import capo_customer_profiles.types.date_dimension

        out["BirthDate"] = capo_customer_profiles.types.date_dimension._serialize_json(
            value["birth_date"]
        )
    if "phone_number" in value:
        import capo_customer_profiles.types.profile_dimension

        out["PhoneNumber"] = (
            capo_customer_profiles.types.profile_dimension._serialize_json(
                value["phone_number"]
            )
        )
    if "business_name" in value:
        import capo_customer_profiles.types.profile_dimension

        out["BusinessName"] = (
            capo_customer_profiles.types.profile_dimension._serialize_json(
                value["business_name"]
            )
        )
    if "business_phone_number" in value:
        import capo_customer_profiles.types.profile_dimension

        out["BusinessPhoneNumber"] = (
            capo_customer_profiles.types.profile_dimension._serialize_json(
                value["business_phone_number"]
            )
        )
    if "home_phone_number" in value:
        import capo_customer_profiles.types.profile_dimension

        out["HomePhoneNumber"] = (
            capo_customer_profiles.types.profile_dimension._serialize_json(
                value["home_phone_number"]
            )
        )
    if "mobile_phone_number" in value:
        import capo_customer_profiles.types.profile_dimension

        out["MobilePhoneNumber"] = (
            capo_customer_profiles.types.profile_dimension._serialize_json(
                value["mobile_phone_number"]
            )
        )
    if "email_address" in value:
        import capo_customer_profiles.types.profile_dimension

        out["EmailAddress"] = (
            capo_customer_profiles.types.profile_dimension._serialize_json(
                value["email_address"]
            )
        )
    if "personal_email_address" in value:
        import capo_customer_profiles.types.profile_dimension

        out["PersonalEmailAddress"] = (
            capo_customer_profiles.types.profile_dimension._serialize_json(
                value["personal_email_address"]
            )
        )
    if "business_email_address" in value:
        import capo_customer_profiles.types.profile_dimension

        out["BusinessEmailAddress"] = (
            capo_customer_profiles.types.profile_dimension._serialize_json(
                value["business_email_address"]
            )
        )
    if "address" in value:
        import capo_customer_profiles.types.address_dimension

        out["Address"] = capo_customer_profiles.types.address_dimension._serialize_json(
            value["address"]
        )
    if "shipping_address" in value:
        import capo_customer_profiles.types.address_dimension

        out["ShippingAddress"] = (
            capo_customer_profiles.types.address_dimension._serialize_json(
                value["shipping_address"]
            )
        )
    if "mailing_address" in value:
        import capo_customer_profiles.types.address_dimension

        out["MailingAddress"] = (
            capo_customer_profiles.types.address_dimension._serialize_json(
                value["mailing_address"]
            )
        )
    if "billing_address" in value:
        import capo_customer_profiles.types.address_dimension

        out["BillingAddress"] = (
            capo_customer_profiles.types.address_dimension._serialize_json(
                value["billing_address"]
            )
        )
    if "attributes" in value:
        import capo_customer_profiles.types.custom_attributes

        out["Attributes"] = (
            capo_customer_profiles.types.custom_attributes._serialize_json(
                value["attributes"]
            )
        )
    if "profile_type" in value:
        import capo_customer_profiles.types.profile_type_dimension

        out["ProfileType"] = (
            capo_customer_profiles.types.profile_type_dimension._serialize_json(
                value["profile_type"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ProfileAttributes:
    out: ProfileAttributes = {}  # type: ignore[typeddict-item]
    if data.get("AccountNumber") is not None:
        import capo_customer_profiles.types.profile_dimension

        out["account_number"] = (
            capo_customer_profiles.types.profile_dimension._deserialize_json(
                data["AccountNumber"]
            )
        )
    if data.get("AdditionalInformation") is not None:
        import capo_customer_profiles.types.extra_length_value_profile_dimension

        out["additional_information"] = (
            capo_customer_profiles.types.extra_length_value_profile_dimension._deserialize_json(
                data["AdditionalInformation"]
            )
        )
    if data.get("FirstName") is not None:
        import capo_customer_profiles.types.profile_dimension

        out["first_name"] = (
            capo_customer_profiles.types.profile_dimension._deserialize_json(
                data["FirstName"]
            )
        )
    if data.get("LastName") is not None:
        import capo_customer_profiles.types.profile_dimension

        out["last_name"] = (
            capo_customer_profiles.types.profile_dimension._deserialize_json(
                data["LastName"]
            )
        )
    if data.get("MiddleName") is not None:
        import capo_customer_profiles.types.profile_dimension

        out["middle_name"] = (
            capo_customer_profiles.types.profile_dimension._deserialize_json(
                data["MiddleName"]
            )
        )
    if data.get("GenderString") is not None:
        import capo_customer_profiles.types.profile_dimension

        out["gender_string"] = (
            capo_customer_profiles.types.profile_dimension._deserialize_json(
                data["GenderString"]
            )
        )
    if data.get("PartyTypeString") is not None:
        import capo_customer_profiles.types.profile_dimension

        out["party_type_string"] = (
            capo_customer_profiles.types.profile_dimension._deserialize_json(
                data["PartyTypeString"]
            )
        )
    if data.get("BirthDate") is not None:
        import capo_customer_profiles.types.date_dimension

        out["birth_date"] = (
            capo_customer_profiles.types.date_dimension._deserialize_json(
                data["BirthDate"]
            )
        )
    if data.get("PhoneNumber") is not None:
        import capo_customer_profiles.types.profile_dimension

        out["phone_number"] = (
            capo_customer_profiles.types.profile_dimension._deserialize_json(
                data["PhoneNumber"]
            )
        )
    if data.get("BusinessName") is not None:
        import capo_customer_profiles.types.profile_dimension

        out["business_name"] = (
            capo_customer_profiles.types.profile_dimension._deserialize_json(
                data["BusinessName"]
            )
        )
    if data.get("BusinessPhoneNumber") is not None:
        import capo_customer_profiles.types.profile_dimension

        out["business_phone_number"] = (
            capo_customer_profiles.types.profile_dimension._deserialize_json(
                data["BusinessPhoneNumber"]
            )
        )
    if data.get("HomePhoneNumber") is not None:
        import capo_customer_profiles.types.profile_dimension

        out["home_phone_number"] = (
            capo_customer_profiles.types.profile_dimension._deserialize_json(
                data["HomePhoneNumber"]
            )
        )
    if data.get("MobilePhoneNumber") is not None:
        import capo_customer_profiles.types.profile_dimension

        out["mobile_phone_number"] = (
            capo_customer_profiles.types.profile_dimension._deserialize_json(
                data["MobilePhoneNumber"]
            )
        )
    if data.get("EmailAddress") is not None:
        import capo_customer_profiles.types.profile_dimension

        out["email_address"] = (
            capo_customer_profiles.types.profile_dimension._deserialize_json(
                data["EmailAddress"]
            )
        )
    if data.get("PersonalEmailAddress") is not None:
        import capo_customer_profiles.types.profile_dimension

        out["personal_email_address"] = (
            capo_customer_profiles.types.profile_dimension._deserialize_json(
                data["PersonalEmailAddress"]
            )
        )
    if data.get("BusinessEmailAddress") is not None:
        import capo_customer_profiles.types.profile_dimension

        out["business_email_address"] = (
            capo_customer_profiles.types.profile_dimension._deserialize_json(
                data["BusinessEmailAddress"]
            )
        )
    if data.get("Address") is not None:
        import capo_customer_profiles.types.address_dimension

        out["address"] = (
            capo_customer_profiles.types.address_dimension._deserialize_json(
                data["Address"]
            )
        )
    if data.get("ShippingAddress") is not None:
        import capo_customer_profiles.types.address_dimension

        out["shipping_address"] = (
            capo_customer_profiles.types.address_dimension._deserialize_json(
                data["ShippingAddress"]
            )
        )
    if data.get("MailingAddress") is not None:
        import capo_customer_profiles.types.address_dimension

        out["mailing_address"] = (
            capo_customer_profiles.types.address_dimension._deserialize_json(
                data["MailingAddress"]
            )
        )
    if data.get("BillingAddress") is not None:
        import capo_customer_profiles.types.address_dimension

        out["billing_address"] = (
            capo_customer_profiles.types.address_dimension._deserialize_json(
                data["BillingAddress"]
            )
        )
    if data.get("Attributes") is not None:
        import capo_customer_profiles.types.custom_attributes

        out["attributes"] = (
            capo_customer_profiles.types.custom_attributes._deserialize_json(
                data["Attributes"]
            )
        )
    if data.get("ProfileType") is not None:
        import capo_customer_profiles.types.profile_type_dimension

        out["profile_type"] = (
            capo_customer_profiles.types.profile_type_dimension._deserialize_json(
                data["ProfileType"]
            )
        )
    return out
