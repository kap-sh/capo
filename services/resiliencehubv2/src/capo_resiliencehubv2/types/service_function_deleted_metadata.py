"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ServiceFunctionDeletedMetadata``."""

from typing_extensions import NotRequired, TypedDict


class ServiceFunctionDeletedMetadata(TypedDict, closed=True):
    service_function_id: NotRequired["str"]
    """<p>The identifier of the deleted service function.</p>"""
    service_function_name: NotRequired["str"]
    """<p>The name of the deleted service function.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceFunctionDeletedMetadata:
    out: ServiceFunctionDeletedMetadata = {}  # type: ignore[typeddict-item]
    if data.get("serviceFunctionId") is not None:
        out["service_function_id"] = data["serviceFunctionId"]
    if data.get("serviceFunctionName") is not None:
        out["service_function_name"] = data["serviceFunctionName"]
    return out
