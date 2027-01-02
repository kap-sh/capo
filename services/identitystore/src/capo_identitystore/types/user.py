"""Generated from Smithy shape ``com.amazonaws.identitystore#User``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_identitystore.types.addresses
    import capo_identitystore.types.date_type
    import capo_identitystore.types.emails
    import capo_identitystore.types.extensions
    import capo_identitystore.types.external_ids
    import capo_identitystore.types.identity_store_id
    import capo_identitystore.types.name
    import capo_identitystore.types.phone_numbers
    import capo_identitystore.types.photos
    import capo_identitystore.types.resource_arn
    import capo_identitystore.types.resource_id
    import capo_identitystore.types.resource_revision
    import capo_identitystore.types.roles
    import capo_identitystore.types.sensitive_string_type
    import capo_identitystore.types.string_type
    import capo_identitystore.types.user_name
    import capo_identitystore.types.user_status


class User(TypedDict, closed=True):
    identity_store_id: "capo_identitystore.types.identity_store_id.IdentityStoreId"
    """<p>The globally unique identifier for the identity store.</p>"""
    user_id: "capo_identitystore.types.resource_id.ResourceId"
    """<p>The identifier for a user in the identity store.</p>"""
    user_arn: "capo_identitystore.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the user in the identity store. For example, <code>arn:aws:identitystore:::user/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111</code>.</p>"""
    revision: "capo_identitystore.types.resource_revision.ResourceRevision"
    """<p>The current revision of the user in the identity store. This value changes each time the user is modified. You can provide it as the <code>Revision</code> parameter of an <code>UpdateUser</code> or <code>DeleteUser</code> request to make the operation conditional on the user not having changed. Treat this value as an opaque token: don't parse it or rely on its format or ordering.</p>"""
    user_name: NotRequired["capo_identitystore.types.user_name.UserName"]
    """<p>A unique string used to identify the user. The length limit is 128 characters. This value can consist of letters, accented characters, symbols, numbers, and punctuation. This value is specified at the time the user is created and stored as an attribute of the user object in the identity store.</p>"""
    external_ids: NotRequired["capo_identitystore.types.external_ids.ExternalIds"]
    """<p>A list of <code>ExternalId</code> objects that contains the identifiers issued to this resource by an external identity provider.</p>"""
    name: NotRequired["capo_identitystore.types.name.Name"]
    """<p>An object containing the name of the user.</p>"""
    display_name: NotRequired[
        "capo_identitystore.types.sensitive_string_type.SensitiveStringType"
    ]
    """<p>A string containing the name of the user that is formatted for display when the user is referenced. For example, "John Doe."</p> <p>Prefix search supports a maximum of 1,000 characters for the string.</p>"""
    nick_name: NotRequired[
        "capo_identitystore.types.sensitive_string_type.SensitiveStringType"
    ]
    """<p>A string containing an alternate name for the user.</p>"""
    profile_url: NotRequired[
        "capo_identitystore.types.sensitive_string_type.SensitiveStringType"
    ]
    """<p>A string containing a URL that might be associated with the user.</p>"""
    emails: NotRequired["capo_identitystore.types.emails.Emails"]
    """<p>A list of <code>Email</code> objects containing email addresses associated with the user.</p>"""
    addresses: NotRequired["capo_identitystore.types.addresses.Addresses"]
    """<p>A list of <code>Address</code> objects containing addresses associated with the user.</p>"""
    phone_numbers: NotRequired["capo_identitystore.types.phone_numbers.PhoneNumbers"]
    """<p>A list of <code>PhoneNumber</code> objects containing phone numbers associated with the user.</p>"""
    user_type: NotRequired[
        "capo_identitystore.types.sensitive_string_type.SensitiveStringType"
    ]
    """<p>A string indicating the type of user. Possible values are left unspecified. The value can vary based on your specific use case.</p>"""
    title: NotRequired[
        "capo_identitystore.types.sensitive_string_type.SensitiveStringType"
    ]
    """<p>A string containing the title of the user. Possible values are left unspecified. The value can vary based on your specific use case.</p>"""
    preferred_language: NotRequired[
        "capo_identitystore.types.sensitive_string_type.SensitiveStringType"
    ]
    """<p>A string containing the preferred language of the user. For example, "American English" or "en-us."</p>"""
    locale: NotRequired[
        "capo_identitystore.types.sensitive_string_type.SensitiveStringType"
    ]
    """<p>A string containing the geographical region or location of the user.</p>"""
    timezone: NotRequired[
        "capo_identitystore.types.sensitive_string_type.SensitiveStringType"
    ]
    """<p>A string containing the time zone of the user.</p>"""
    user_status: NotRequired["capo_identitystore.types.user_status.UserStatus"]
    """<p>The current status of the user account.</p>"""
    photos: NotRequired["capo_identitystore.types.photos.Photos"]
    """<p>A list of photos associated with the user. Users can have up to 3 photos with metadata including type, display name, and primary designation.</p>"""
    website: NotRequired[
        "capo_identitystore.types.sensitive_string_type.SensitiveStringType"
    ]
    """<p>The user's personal website or blog URL. This field stores website information for personal or professional use.</p>"""
    birthdate: NotRequired[
        "capo_identitystore.types.sensitive_string_type.SensitiveStringType"
    ]
    """<p>The user's birthdate in YYYY-MM-DD format. This field stores personal birthdate information for the user.</p>"""
    roles: NotRequired["capo_identitystore.types.roles.Roles"]
    """<p>A list of <code>Role</code> objects containing roles associated with the user.</p>"""
    created_at: NotRequired["capo_identitystore.types.date_type.DateType"]
    """<p>The date and time the user was created.</p>"""
    created_by: NotRequired["capo_identitystore.types.string_type.StringType"]
    """<p>The identifier of the user or system that created the user.</p>"""
    updated_at: NotRequired["capo_identitystore.types.date_type.DateType"]
    """<p>The date and time the user was last updated.</p>"""
    updated_by: NotRequired["capo_identitystore.types.string_type.StringType"]
    """<p>The identifier of the user or system that last updated the user.</p>"""
    extensions: NotRequired["capo_identitystore.types.extensions.Extensions"]
    """<p>A map of explicitly requested attribute extensions associated with the user. Not populated if the user has no requested extensions.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> User:
    out: User = {}  # type: ignore[typeddict-item]
    if data.get("IdentityStoreId") is not None:
        out["identity_store_id"] = data["IdentityStoreId"]
    else:
        out["identity_store_id"] = ""
    if data.get("UserId") is not None:
        out["user_id"] = data["UserId"]
    else:
        out["user_id"] = ""
    if data.get("UserArn") is not None:
        out["user_arn"] = data["UserArn"]
    else:
        out["user_arn"] = ""
    if data.get("Revision") is not None:
        out["revision"] = data["Revision"]
    else:
        out["revision"] = ""
    if data.get("UserName") is not None:
        out["user_name"] = data["UserName"]
    if data.get("ExternalIds") is not None:
        import capo_identitystore.types.external_ids

        out["external_ids"] = (
            capo_identitystore.types.external_ids._deserialize_aws_json_1_1(
                data["ExternalIds"]
            )
        )
    if data.get("Name") is not None:
        import capo_identitystore.types.name

        out["name"] = capo_identitystore.types.name._deserialize_aws_json_1_1(
            data["Name"]
        )
    if data.get("DisplayName") is not None:
        out["display_name"] = data["DisplayName"]
    if data.get("NickName") is not None:
        out["nick_name"] = data["NickName"]
    if data.get("ProfileUrl") is not None:
        out["profile_url"] = data["ProfileUrl"]
    if data.get("Emails") is not None:
        import capo_identitystore.types.emails

        out["emails"] = capo_identitystore.types.emails._deserialize_aws_json_1_1(
            data["Emails"]
        )
    if data.get("Addresses") is not None:
        import capo_identitystore.types.addresses

        out["addresses"] = capo_identitystore.types.addresses._deserialize_aws_json_1_1(
            data["Addresses"]
        )
    if data.get("PhoneNumbers") is not None:
        import capo_identitystore.types.phone_numbers

        out["phone_numbers"] = (
            capo_identitystore.types.phone_numbers._deserialize_aws_json_1_1(
                data["PhoneNumbers"]
            )
        )
    if data.get("UserType") is not None:
        out["user_type"] = data["UserType"]
    if data.get("Title") is not None:
        out["title"] = data["Title"]
    if data.get("PreferredLanguage") is not None:
        out["preferred_language"] = data["PreferredLanguage"]
    if data.get("Locale") is not None:
        out["locale"] = data["Locale"]
    if data.get("Timezone") is not None:
        out["timezone"] = data["Timezone"]
    if data.get("UserStatus") is not None:
        import capo_identitystore.types.user_status

        out["user_status"] = (
            capo_identitystore.types.user_status._deserialize_aws_json_1_1(
                data["UserStatus"]
            )
        )
    if data.get("Photos") is not None:
        import capo_identitystore.types.photos

        out["photos"] = capo_identitystore.types.photos._deserialize_aws_json_1_1(
            data["Photos"]
        )
    if data.get("Website") is not None:
        out["website"] = data["Website"]
    if data.get("Birthdate") is not None:
        out["birthdate"] = data["Birthdate"]
    if data.get("Roles") is not None:
        import capo_identitystore.types.roles

        out["roles"] = capo_identitystore.types.roles._deserialize_aws_json_1_1(
            data["Roles"]
        )
    if data.get("CreatedAt") is not None:
        import capo_identitystore.types.date_type

        out["created_at"] = (
            capo_identitystore.types.date_type._deserialize_aws_json_1_1(
                data["CreatedAt"]
            )
        )
    if data.get("CreatedBy") is not None:
        out["created_by"] = data["CreatedBy"]
    if data.get("UpdatedAt") is not None:
        import capo_identitystore.types.date_type

        out["updated_at"] = (
            capo_identitystore.types.date_type._deserialize_aws_json_1_1(
                data["UpdatedAt"]
            )
        )
    if data.get("UpdatedBy") is not None:
        out["updated_by"] = data["UpdatedBy"]
    if data.get("Extensions") is not None:
        import capo_identitystore.types.extensions

        out["extensions"] = (
            capo_identitystore.types.extensions._deserialize_aws_json_1_1(
                data["Extensions"]
            )
        )
    return out


def _redact_sensitive(value: User) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "user_name" in value:
        out["user_name"] = "*** Sensitive Data Redacted ***"
    if "external_ids" in value:
        import capo_identitystore.types.external_ids

        out["external_ids"] = capo_identitystore.types.external_ids._redact_sensitive(
            value["external_ids"]
        )
    if "name" in value:
        import capo_identitystore.types.name

        out["name"] = capo_identitystore.types.name._redact_sensitive(value["name"])
    if "display_name" in value:
        out["display_name"] = "*** Sensitive Data Redacted ***"
    if "nick_name" in value:
        out["nick_name"] = "*** Sensitive Data Redacted ***"
    if "profile_url" in value:
        out["profile_url"] = "*** Sensitive Data Redacted ***"
    if "emails" in value:
        import capo_identitystore.types.emails

        out["emails"] = capo_identitystore.types.emails._redact_sensitive(
            value["emails"]
        )
    if "addresses" in value:
        import capo_identitystore.types.addresses

        out["addresses"] = capo_identitystore.types.addresses._redact_sensitive(
            value["addresses"]
        )
    if "phone_numbers" in value:
        import capo_identitystore.types.phone_numbers

        out["phone_numbers"] = capo_identitystore.types.phone_numbers._redact_sensitive(
            value["phone_numbers"]
        )
    if "user_type" in value:
        out["user_type"] = "*** Sensitive Data Redacted ***"
    if "title" in value:
        out["title"] = "*** Sensitive Data Redacted ***"
    if "preferred_language" in value:
        out["preferred_language"] = "*** Sensitive Data Redacted ***"
    if "locale" in value:
        out["locale"] = "*** Sensitive Data Redacted ***"
    if "timezone" in value:
        out["timezone"] = "*** Sensitive Data Redacted ***"
    if "photos" in value:
        import capo_identitystore.types.photos

        out["photos"] = capo_identitystore.types.photos._redact_sensitive(
            value["photos"]
        )
    if "website" in value:
        out["website"] = "*** Sensitive Data Redacted ***"
    if "birthdate" in value:
        out["birthdate"] = "*** Sensitive Data Redacted ***"
    if "roles" in value:
        import capo_identitystore.types.roles

        out["roles"] = capo_identitystore.types.roles._redact_sensitive(value["roles"])
    return out
