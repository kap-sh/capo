"""Generated from Smithy shape ``com.amazonaws.lakeformation#RLSContribution``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.condition
    import capo_lakeformation.types.data_lake_principal
    import capo_lakeformation.types.resource
    import capo_lakeformation.types.value_string


class RLSContribution(TypedDict, closed=True):
    principal: NotRequired[
        "capo_lakeformation.types.data_lake_principal.DataLakePrincipal"
    ]
    """<p>The principal that the policy is attached to.</p>"""
    resource: NotRequired["capo_lakeformation.types.resource.Resource"]
    """<p>The resource that the policy is attached to.</p>"""
    policy_name: NotRequired["capo_lakeformation.types.value_string.ValueString"]
    """<p>The name of the row-level security policy.</p>"""
    issuing_source: NotRequired["capo_lakeformation.types.value_string.ValueString"]
    """<p>How the policy applies to the principal, for example <code>Explicitly Attached</code>.</p>"""
    condition: NotRequired["capo_lakeformation.types.condition.Condition"]
    """<p>The condition of the attachment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RLSContribution:
    out: RLSContribution = {}  # type: ignore[typeddict-item]
    if data.get("Principal") is not None:
        import capo_lakeformation.types.data_lake_principal

        out["principal"] = (
            capo_lakeformation.types.data_lake_principal._deserialize_json(
                data["Principal"]
            )
        )
    if data.get("Resource") is not None:
        import capo_lakeformation.types.resource

        out["resource"] = capo_lakeformation.types.resource._deserialize_json(
            data["Resource"]
        )
    if data.get("PolicyName") is not None:
        out["policy_name"] = data["PolicyName"]
    if data.get("IssuingSource") is not None:
        out["issuing_source"] = data["IssuingSource"]
    if data.get("Condition") is not None:
        import capo_lakeformation.types.condition

        out["condition"] = capo_lakeformation.types.condition._deserialize_json(
            data["Condition"]
        )
    return out
