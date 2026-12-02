"""Generated from Smithy shape ``com.amazonaws.assurance#CreateProjectInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.environment_arn
    import capo_assurance.types.project_name
    import capo_assurance.types.resource_filters_list


class CreateProjectInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""
    project: "capo_assurance.types.project_name.ProjectName"
    """<p>The name of the project.</p>"""
    resource_filters: NotRequired[
        "capo_assurance.types.resource_filters_list.ResourceFiltersList"
    ]
    """<p>The filters that determine which resources are in scope.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateProjectInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["project"] = value["project"]
    if "resource_filters" in value:
        import capo_assurance.types.resource_filters_list

        out["resourceFilters"] = (
            capo_assurance.types.resource_filters_list.serialize_cbor(
                value["resource_filters"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> CreateProjectInput:
    out: CreateProjectInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("project") is not None:
        out["project"] = data["project"]
    else:
        out["project"] = ""
    if data.get("resourceFilters") is not None:
        import capo_assurance.types.resource_filters_list

        out["resource_filters"] = (
            capo_assurance.types.resource_filters_list.deserialize_cbor(
                data["resourceFilters"]
            )
        )
    return out
