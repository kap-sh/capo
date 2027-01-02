"""Generated from Smithy shape ``com.amazonaws.lakeformation#DetachRLSPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.condition
    import capo_lakeformation.types.data_lake_principal
    import capo_lakeformation.types.name_string
    import capo_lakeformation.types.nullable_boolean
    import capo_lakeformation.types.resource


class DetachRLSPolicyRequest(TypedDict, closed=True):
    name: "capo_lakeformation.types.name_string.NameString"
    """<p>The name of the row-level security policy to detach.</p>"""
    resource: "capo_lakeformation.types.resource.Resource"
    """<p>The resource from which the row-level security policy is detached.</p>"""
    principal: NotRequired[
        "capo_lakeformation.types.data_lake_principal.DataLakePrincipal"
    ]
    """<p>The principal for which the row-level security policy is detached.</p>"""
    condition: NotRequired["capo_lakeformation.types.condition.Condition"]
    """<p>A Lake Formation condition, which applies to the row-level security policy attachment and contains an expression.</p>"""
    remove_default: NotRequired[
        "capo_lakeformation.types.nullable_boolean.NullableBoolean"
    ]
    """<p>Indicates whether to remove this policy as the default row-level security policy for the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DetachRLSPolicyRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    import capo_lakeformation.types.resource

    out["Resource"] = capo_lakeformation.types.resource._serialize_json(
        value["resource"]
    )
    if "principal" in value:
        import capo_lakeformation.types.data_lake_principal

        out["Principal"] = capo_lakeformation.types.data_lake_principal._serialize_json(
            value["principal"]
        )
    if "condition" in value:
        import capo_lakeformation.types.condition

        out["Condition"] = capo_lakeformation.types.condition._serialize_json(
            value["condition"]
        )
    if "remove_default" in value:
        out["RemoveDefault"] = value["remove_default"]
    return out
