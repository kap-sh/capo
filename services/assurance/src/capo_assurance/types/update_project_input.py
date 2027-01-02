"""Generated from Smithy shape ``com.amazonaws.assurance#UpdateProjectInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.environment_arn
    import capo_assurance.types.project_name
    import capo_assurance.types.resource_filters_list


class UpdateProjectInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""
    project: "capo_assurance.types.project_name.ProjectName"
    """<p>The name of the project.</p>"""
    resource_filters: NotRequired[
        "capo_assurance.types.resource_filters_list.ResourceFiltersList"
    ]
    """<p>The filters that determine which resources are in scope.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateProjectInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["project"] = value["project"]
    if "resource_filters" in value:
        import capo_assurance.types.resource_filters_list

        out["resourceFilters"] = (
            capo_assurance.types.resource_filters_list._serialize_cbor(
                value["resource_filters"]
            )
        )
    return out
