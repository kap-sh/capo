"""Generated from Smithy shape ``com.amazonaws.connect#AuthenticationProfileSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.authentication_profile_id
    import capo_connect.types.authentication_profile_name
    import capo_connect.types.boolean
    import capo_connect.types.region_name
    import capo_connect.types.timestamp


class AuthenticationProfileSummary(TypedDict, closed=True):
    id: NotRequired[
        "capo_connect.types.authentication_profile_id.AuthenticationProfileId"
    ]
    """<p>The unique identifier of the authentication profile.</p>"""
    arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the authentication profile summary.</p>"""
    name: NotRequired[
        "capo_connect.types.authentication_profile_name.AuthenticationProfileName"
    ]
    """<p>The name of the authentication profile summary.</p>"""
    is_default: "capo_connect.types.boolean.Boolean"
    """<p>Shows whether the authentication profile is the default authentication profile for the Connect Customer instance. The default authentication profile applies to all agents in a Connect Customer instance, unless overridden by another authentication profile.</p>"""
    last_modified_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when the authentication profile summary was last modified.</p>"""
    last_modified_region: NotRequired["capo_connect.types.region_name.RegionName"]
    """<p>The Amazon Web Services Region when the authentication profile summary was last modified.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AuthenticationProfileSummary) -> dict:
    out: dict = {}
    if "id" in value:
        out["Id"] = value["id"]
    if "arn" in value:
        out["Arn"] = value["arn"]
    if "name" in value:
        out["Name"] = value["name"]
    out["IsDefault"] = value.get("is_default", False)
    if "last_modified_time" in value:
        import capo_connect.types.timestamp

        out["LastModifiedTime"] = capo_connect.types.timestamp.serialize_json(
            value["last_modified_time"]
        )
    if "last_modified_region" in value:
        out["LastModifiedRegion"] = value["last_modified_region"]
    return out


def deserialize_json(data: dict) -> AuthenticationProfileSummary:
    out: AuthenticationProfileSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("IsDefault") is not None:
        out["is_default"] = data["IsDefault"]
    else:
        out["is_default"] = False
    if data.get("LastModifiedTime") is not None:
        import capo_connect.types.timestamp

        out["last_modified_time"] = capo_connect.types.timestamp.deserialize_json(
            data["LastModifiedTime"]
        )
    if data.get("LastModifiedRegion") is not None:
        out["last_modified_region"] = data["LastModifiedRegion"]
    return out
