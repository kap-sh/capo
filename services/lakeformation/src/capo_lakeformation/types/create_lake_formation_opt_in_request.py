"""Generated from Smithy shape ``com.amazonaws.lakeformation#CreateLakeFormationOptInRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.condition
    import capo_lakeformation.types.data_lake_principal
    import capo_lakeformation.types.resource


class CreateLakeFormationOptInRequest(TypedDict, closed=True):
    principal: "capo_lakeformation.types.data_lake_principal.DataLakePrincipal"
    resource: "capo_lakeformation.types.resource.Resource"
    condition: NotRequired["capo_lakeformation.types.condition.Condition"]


# --- restJson1 ser/de ---
def _serialize_json(value: CreateLakeFormationOptInRequest) -> dict:
    out: dict = {}
    import capo_lakeformation.types.data_lake_principal

    out["Principal"] = capo_lakeformation.types.data_lake_principal._serialize_json(
        value["principal"]
    )
    import capo_lakeformation.types.resource

    out["Resource"] = capo_lakeformation.types.resource._serialize_json(
        value["resource"]
    )
    if "condition" in value:
        import capo_lakeformation.types.condition

        out["Condition"] = capo_lakeformation.types.condition._serialize_json(
            value["condition"]
        )
    return out
