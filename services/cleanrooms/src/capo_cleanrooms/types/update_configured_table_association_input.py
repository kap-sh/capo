"""Generated from Smithy shape ``com.amazonaws.cleanrooms#UpdateConfiguredTableAssociationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.configured_table_association_identifier
    import capo_cleanrooms.types.membership_identifier
    import capo_cleanrooms.types.role_arn
    import capo_cleanrooms.types.table_description


class UpdateConfiguredTableAssociationInput(TypedDict, closed=True):
    configured_table_association_identifier: "capo_cleanrooms.types.configured_table_association_identifier.ConfiguredTableAssociationIdentifier"
    """<p>The unique identifier for the configured table association to update. Currently accepts the configured table association ID.</p>"""
    membership_identifier: (
        "capo_cleanrooms.types.membership_identifier.MembershipIdentifier"
    )
    """<p>The unique ID for the membership that the configured table association belongs to.</p>"""
    description: NotRequired["capo_cleanrooms.types.table_description.TableDescription"]
    """<p>A new description for the configured table association.</p>"""
    role_arn: NotRequired["capo_cleanrooms.types.role_arn.RoleArn"]
    """<p>The service will assume this role to access catalog metadata and query the table.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateConfiguredTableAssociationInput) -> dict:
    out: dict = {}
    if "description" in value:
        out["description"] = value["description"]
    if "role_arn" in value:
        out["roleArn"] = value["role_arn"]
    return out


def deserialize_json(data: dict) -> UpdateConfiguredTableAssociationInput:
    out: UpdateConfiguredTableAssociationInput = {}  # type: ignore[typeddict-item]
    if data.get("configuredTableAssociationIdentifier") is not None:
        out["configured_table_association_identifier"] = data[
            "configuredTableAssociationIdentifier"
        ]
    else:
        out["configured_table_association_identifier"] = ""
    if data.get("membershipIdentifier") is not None:
        out["membership_identifier"] = data["membershipIdentifier"]
    else:
        out["membership_identifier"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    return out
