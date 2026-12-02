"""Generated from Smithy shape ``com.amazonaws.lakeformation#AccessContribution``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.condition
    import capo_lakeformation.types.data_lake_principal
    import capo_lakeformation.types.permission_list
    import capo_lakeformation.types.resource
    import capo_lakeformation.types.value_string


class AccessContribution(TypedDict, closed=True):
    principal: NotRequired[
        "capo_lakeformation.types.data_lake_principal.DataLakePrincipal"
    ]
    """<p>The principal that the permission was granted to.</p>"""
    resource: NotRequired["capo_lakeformation.types.resource.Resource"]
    """<p>The resource that the permission was granted on.</p>"""
    actions: NotRequired["capo_lakeformation.types.permission_list.PermissionList"]
    """<p>The permissions that contributed to the principal's access.</p>"""
    issuing_source: NotRequired["capo_lakeformation.types.value_string.ValueString"]
    """<p>How the permission applies to the principal, for example <code>Explicitly Granted</code> or <code>Data Lake Administrator</code>.</p>"""
    condition: NotRequired["capo_lakeformation.types.condition.Condition"]
    """<p>The condition of the permission.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AccessContribution) -> dict:
    out: dict = {}
    if "principal" in value:
        import capo_lakeformation.types.data_lake_principal

        out["Principal"] = capo_lakeformation.types.data_lake_principal.serialize_json(
            value["principal"]
        )
    if "resource" in value:
        import capo_lakeformation.types.resource

        out["Resource"] = capo_lakeformation.types.resource.serialize_json(
            value["resource"]
        )
    if "actions" in value:
        import capo_lakeformation.types.permission_list

        out["Actions"] = capo_lakeformation.types.permission_list.serialize_json(
            value["actions"]
        )
    if "issuing_source" in value:
        out["IssuingSource"] = value["issuing_source"]
    if "condition" in value:
        import capo_lakeformation.types.condition

        out["Condition"] = capo_lakeformation.types.condition.serialize_json(
            value["condition"]
        )
    return out


def deserialize_json(data: dict) -> AccessContribution:
    out: AccessContribution = {}  # type: ignore[typeddict-item]
    if data.get("Principal") is not None:
        import capo_lakeformation.types.data_lake_principal

        out["principal"] = (
            capo_lakeformation.types.data_lake_principal.deserialize_json(
                data["Principal"]
            )
        )
    if data.get("Resource") is not None:
        import capo_lakeformation.types.resource

        out["resource"] = capo_lakeformation.types.resource.deserialize_json(
            data["Resource"]
        )
    if data.get("Actions") is not None:
        import capo_lakeformation.types.permission_list

        out["actions"] = capo_lakeformation.types.permission_list.deserialize_json(
            data["Actions"]
        )
    if data.get("IssuingSource") is not None:
        out["issuing_source"] = data["IssuingSource"]
    if data.get("Condition") is not None:
        import capo_lakeformation.types.condition

        out["condition"] = capo_lakeformation.types.condition.deserialize_json(
            data["Condition"]
        )
    return out
