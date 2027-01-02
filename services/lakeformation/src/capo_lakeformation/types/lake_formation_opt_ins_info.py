"""Generated from Smithy shape ``com.amazonaws.lakeformation#LakeFormationOptInsInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.condition
    import capo_lakeformation.types.data_lake_principal
    import capo_lakeformation.types.last_modified_timestamp
    import capo_lakeformation.types.name_string
    import capo_lakeformation.types.resource


class LakeFormationOptInsInfo(TypedDict, closed=True):
    resource: NotRequired["capo_lakeformation.types.resource.Resource"]
    principal: NotRequired[
        "capo_lakeformation.types.data_lake_principal.DataLakePrincipal"
    ]
    condition: NotRequired["capo_lakeformation.types.condition.Condition"]
    """<p>A Lake Formation condition, which applies to permissions and opt-ins that contain an expression.</p>"""
    last_modified: NotRequired[
        "capo_lakeformation.types.last_modified_timestamp.LastModifiedTimestamp"
    ]
    """<p>The last modified date and time of the record.</p>"""
    last_updated_by: NotRequired["capo_lakeformation.types.name_string.NameString"]
    """<p>The user who updated the record.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LakeFormationOptInsInfo:
    out: LakeFormationOptInsInfo = {}  # type: ignore[typeddict-item]
    if data.get("Resource") is not None:
        import capo_lakeformation.types.resource

        out["resource"] = capo_lakeformation.types.resource._deserialize_json(
            data["Resource"]
        )
    if data.get("Principal") is not None:
        import capo_lakeformation.types.data_lake_principal

        out["principal"] = (
            capo_lakeformation.types.data_lake_principal._deserialize_json(
                data["Principal"]
            )
        )
    if data.get("Condition") is not None:
        import capo_lakeformation.types.condition

        out["condition"] = capo_lakeformation.types.condition._deserialize_json(
            data["Condition"]
        )
    if data.get("LastModified") is not None:
        import capo_lakeformation.types.last_modified_timestamp

        out["last_modified"] = (
            capo_lakeformation.types.last_modified_timestamp._deserialize_json(
                data["LastModified"]
            )
        )
    if data.get("LastUpdatedBy") is not None:
        out["last_updated_by"] = data["LastUpdatedBy"]
    return out
