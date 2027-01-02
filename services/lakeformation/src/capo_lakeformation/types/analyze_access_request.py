"""Generated from Smithy shape ``com.amazonaws.lakeformation#AnalyzeAccessRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.analyze_access_group_list
    import capo_lakeformation.types.context_attributes_list
    import capo_lakeformation.types.data_lake_principal
    import capo_lakeformation.types.resource


class AnalyzeAccessRequest(TypedDict, closed=True):
    principal: "capo_lakeformation.types.data_lake_principal.DataLakePrincipal"
    """<p>The principal whose access to analyze.</p>"""
    groups: NotRequired[
        "capo_lakeformation.types.analyze_access_group_list.AnalyzeAccessGroupList"
    ]
    """<p>For an IAM Identity Center principal, the Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role that its session uses. Only one role is supported.</p>"""
    context_attributes: NotRequired[
        "capo_lakeformation.types.context_attributes_list.ContextAttributesList"
    ]
    """<p>Attributes that override the principal's attributes for the analysis. You can specify up to 50 attributes. If you don't specify any, the analysis uses the principal's existing attributes.</p>"""
    resource: "capo_lakeformation.types.resource.Resource"
    """<p>The resource on which to analyze access.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyzeAccessRequest) -> dict:
    out: dict = {}
    import capo_lakeformation.types.data_lake_principal

    out["Principal"] = capo_lakeformation.types.data_lake_principal._serialize_json(
        value["principal"]
    )
    if "groups" in value:
        import capo_lakeformation.types.analyze_access_group_list

        out["Groups"] = (
            capo_lakeformation.types.analyze_access_group_list._serialize_json(
                value["groups"]
            )
        )
    if "context_attributes" in value:
        import capo_lakeformation.types.context_attributes_list

        out["ContextAttributes"] = (
            capo_lakeformation.types.context_attributes_list._serialize_json(
                value["context_attributes"]
            )
        )
    import capo_lakeformation.types.resource

    out["Resource"] = capo_lakeformation.types.resource._serialize_json(
        value["resource"]
    )
    return out
