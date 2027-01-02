"""Generated from Smithy shape ``com.amazonaws.workmail#GetImpersonationRoleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.impersonation_role_description
    import capo_workmail.types.impersonation_role_id
    import capo_workmail.types.impersonation_role_name
    import capo_workmail.types.impersonation_role_type
    import capo_workmail.types.impersonation_rule_list
    import capo_workmail.types.timestamp


class GetImpersonationRoleResponse(TypedDict, closed=True):
    impersonation_role_id: NotRequired[
        "capo_workmail.types.impersonation_role_id.ImpersonationRoleId"
    ]
    """<p>The impersonation role ID.</p>"""
    name: NotRequired[
        "capo_workmail.types.impersonation_role_name.ImpersonationRoleName"
    ]
    """<p>The impersonation role name.</p>"""
    type: NotRequired[
        "capo_workmail.types.impersonation_role_type.ImpersonationRoleType"
    ]
    """<p>The impersonation role type.</p>"""
    description: NotRequired[
        "capo_workmail.types.impersonation_role_description.ImpersonationRoleDescription"
    ]
    """<p>The impersonation role description.</p>"""
    rules: NotRequired[
        "capo_workmail.types.impersonation_rule_list.ImpersonationRuleList"
    ]
    """<p>The list of rules for the given impersonation role.</p>"""
    date_created: NotRequired["capo_workmail.types.timestamp.Timestamp"]
    """<p>The date when the impersonation role was created.</p>"""
    date_modified: NotRequired["capo_workmail.types.timestamp.Timestamp"]
    """<p>The date when the impersonation role was last modified.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetImpersonationRoleResponse:
    out: GetImpersonationRoleResponse = {}  # type: ignore[typeddict-item]
    if data.get("ImpersonationRoleId") is not None:
        out["impersonation_role_id"] = data["ImpersonationRoleId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Type") is not None:
        import capo_workmail.types.impersonation_role_type

        out["type"] = (
            capo_workmail.types.impersonation_role_type._deserialize_aws_json_1_1(
                data["Type"]
            )
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Rules") is not None:
        import capo_workmail.types.impersonation_rule_list

        out["rules"] = (
            capo_workmail.types.impersonation_rule_list._deserialize_aws_json_1_1(
                data["Rules"]
            )
        )
    if data.get("DateCreated") is not None:
        import capo_workmail.types.timestamp

        out["date_created"] = capo_workmail.types.timestamp._deserialize_aws_json_1_1(
            data["DateCreated"]
        )
    if data.get("DateModified") is not None:
        import capo_workmail.types.timestamp

        out["date_modified"] = capo_workmail.types.timestamp._deserialize_aws_json_1_1(
            data["DateModified"]
        )
    return out
