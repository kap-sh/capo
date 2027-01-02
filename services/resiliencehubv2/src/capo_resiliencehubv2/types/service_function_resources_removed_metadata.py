"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ServiceFunctionResourcesRemovedMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.arn_list


class ServiceFunctionResourcesRemovedMetadata(TypedDict, closed=True):
    service_function_id: NotRequired["str"]
    """<p>The identifier of the service function.</p>"""
    service_function_name: NotRequired["str"]
    """<p>The name of the service function.</p>"""
    resources_removed: NotRequired["capo_resiliencehubv2.types.arn_list.ArnList"]
    """<p>The list of resource ARNs that were removed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceFunctionResourcesRemovedMetadata:
    out: ServiceFunctionResourcesRemovedMetadata = {}  # type: ignore[typeddict-item]
    if data.get("serviceFunctionId") is not None:
        out["service_function_id"] = data["serviceFunctionId"]
    if data.get("serviceFunctionName") is not None:
        out["service_function_name"] = data["serviceFunctionName"]
    if data.get("resourcesRemoved") is not None:
        import capo_resiliencehubv2.types.arn_list

        out["resources_removed"] = (
            capo_resiliencehubv2.types.arn_list._deserialize_json(
                data["resourcesRemoved"]
            )
        )
    return out
