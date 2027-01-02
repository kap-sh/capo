"""Generated from Smithy shape ``com.amazonaws.assurance#CreateProjectOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.project_name
    import capo_assurance.types.resource_filters_list


class CreateProjectOutput(TypedDict, closed=True):
    project: NotRequired["capo_assurance.types.project_name.ProjectName"]
    """<p>The name of the project.</p>"""
    resource_filters: NotRequired[
        "capo_assurance.types.resource_filters_list.ResourceFiltersList"
    ]
    """<p>The filters that determine which resources are in scope.</p>"""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreateProjectOutput:
    out: CreateProjectOutput = {}  # type: ignore[typeddict-item]
    if data.get("project") is not None:
        out["project"] = data["project"]
    if data.get("resourceFilters") is not None:
        import capo_assurance.types.resource_filters_list

        out["resource_filters"] = (
            capo_assurance.types.resource_filters_list._deserialize_cbor(
                data["resourceFilters"]
            )
        )
    return out
