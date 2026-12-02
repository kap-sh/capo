"""Generated from Smithy shape ``com.amazonaws.lakeformation#AnalyzeAccessRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_lakeformation.errors import DeserializationError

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
def serialize_json(value: AnalyzeAccessRequest) -> dict:
    out: dict = {}
    import capo_lakeformation.types.data_lake_principal

    out["Principal"] = capo_lakeformation.types.data_lake_principal.serialize_json(
        value["principal"]
    )
    if "groups" in value:
        import capo_lakeformation.types.analyze_access_group_list

        out["Groups"] = (
            capo_lakeformation.types.analyze_access_group_list.serialize_json(
                value["groups"]
            )
        )
    if "context_attributes" in value:
        import capo_lakeformation.types.context_attributes_list

        out["ContextAttributes"] = (
            capo_lakeformation.types.context_attributes_list.serialize_json(
                value["context_attributes"]
            )
        )
    import capo_lakeformation.types.resource

    out["Resource"] = capo_lakeformation.types.resource.serialize_json(
        value["resource"]
    )
    return out


def deserialize_json(data: dict) -> AnalyzeAccessRequest:
    out: AnalyzeAccessRequest = {}  # type: ignore[typeddict-item]
    if data.get("Principal") is not None:
        import capo_lakeformation.types.data_lake_principal

        out["principal"] = (
            capo_lakeformation.types.data_lake_principal.deserialize_json(
                data["Principal"]
            )
        )
    else:
        raise DeserializationError("AnalyzeAccessRequest.principal required")
    if data.get("Groups") is not None:
        import capo_lakeformation.types.analyze_access_group_list

        out["groups"] = (
            capo_lakeformation.types.analyze_access_group_list.deserialize_json(
                data["Groups"]
            )
        )
    if data.get("ContextAttributes") is not None:
        import capo_lakeformation.types.context_attributes_list

        out["context_attributes"] = (
            capo_lakeformation.types.context_attributes_list.deserialize_json(
                data["ContextAttributes"]
            )
        )
    if data.get("Resource") is not None:
        import capo_lakeformation.types.resource

        out["resource"] = capo_lakeformation.types.resource.deserialize_json(
            data["Resource"]
        )
    else:
        raise DeserializationError("AnalyzeAccessRequest.resource required")
    return out
