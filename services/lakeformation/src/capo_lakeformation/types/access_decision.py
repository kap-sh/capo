"""Generated from Smithy shape ``com.amazonaws.lakeformation#AccessDecision``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.access_contribution_list
    import capo_lakeformation.types.data_lake_principal
    import capo_lakeformation.types.permission_list
    import capo_lakeformation.types.rls_contribution_list
    import capo_lakeformation.types.select_action_details


class AccessDecision(TypedDict, closed=True):
    principal: NotRequired[
        "capo_lakeformation.types.data_lake_principal.DataLakePrincipal"
    ]
    """<p>The principal.</p>"""
    authorized_actions: NotRequired[
        "capo_lakeformation.types.permission_list.PermissionList"
    ]
    """<p>The actions the principal is authorized to perform on the resource.</p>"""
    select_action_details: NotRequired[
        "capo_lakeformation.types.select_action_details.SelectActionDetails"
    ]
    """<p>Details about the principal's <code>SELECT</code> access on the table.</p>"""
    contributing_grants: NotRequired[
        "capo_lakeformation.types.access_contribution_list.AccessContributionList"
    ]
    """<p>The permissions that contributed to the principal's access.</p>"""
    contributing_rls_policies: NotRequired[
        "capo_lakeformation.types.rls_contribution_list.RLSContributionList"
    ]
    """<p>The row-level security policies that filter the principal's rows.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccessDecision:
    out: AccessDecision = {}  # type: ignore[typeddict-item]
    if data.get("Principal") is not None:
        import capo_lakeformation.types.data_lake_principal

        out["principal"] = (
            capo_lakeformation.types.data_lake_principal._deserialize_json(
                data["Principal"]
            )
        )
    if data.get("AuthorizedActions") is not None:
        import capo_lakeformation.types.permission_list

        out["authorized_actions"] = (
            capo_lakeformation.types.permission_list._deserialize_json(
                data["AuthorizedActions"]
            )
        )
    if data.get("SelectActionDetails") is not None:
        import capo_lakeformation.types.select_action_details

        out["select_action_details"] = (
            capo_lakeformation.types.select_action_details._deserialize_json(
                data["SelectActionDetails"]
            )
        )
    if data.get("ContributingGrants") is not None:
        import capo_lakeformation.types.access_contribution_list

        out["contributing_grants"] = (
            capo_lakeformation.types.access_contribution_list._deserialize_json(
                data["ContributingGrants"]
            )
        )
    if data.get("ContributingRLSPolicies") is not None:
        import capo_lakeformation.types.rls_contribution_list

        out["contributing_rls_policies"] = (
            capo_lakeformation.types.rls_contribution_list._deserialize_json(
                data["ContributingRLSPolicies"]
            )
        )
    return out
