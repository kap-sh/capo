"""Generated from Smithy shape ``com.amazonaws.lakeformation#AttachRLSPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.condition
    import capo_lakeformation.types.data_lake_principal
    import capo_lakeformation.types.name_string
    import capo_lakeformation.types.nullable_boolean
    import capo_lakeformation.types.resource


class AttachRLSPolicyRequest(TypedDict, closed=True):
    name: "capo_lakeformation.types.name_string.NameString"
    """<p>The name of the row-level security policy to attach.</p>"""
    resource: "capo_lakeformation.types.resource.Resource"
    """<p>The resource to which the row-level security policy is attached.</p>"""
    principal: NotRequired[
        "capo_lakeformation.types.data_lake_principal.DataLakePrincipal"
    ]
    """<p>The principal to which the row-level security policy applies.</p>"""
    condition: NotRequired["capo_lakeformation.types.condition.Condition"]
    """<p>A Lake Formation condition, which applies to the row-level security policy attachment and contains an expression.</p>"""
    set_default: NotRequired[
        "capo_lakeformation.types.nullable_boolean.NullableBoolean"
    ]
    """<p>Indicates whether this policy becomes the default row-level security policy for the resource. The default policy applies to all principals by default.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AttachRLSPolicyRequest) -> dict:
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
    if "set_default" in value:
        out["SetDefault"] = value["set_default"]
    return out
