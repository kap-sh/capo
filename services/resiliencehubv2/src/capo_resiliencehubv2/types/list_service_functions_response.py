"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ListServiceFunctionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.next_token
    import capo_resiliencehubv2.types.service_function_list


class ListServiceFunctionsResponse(TypedDict, closed=True):
    service_functions: (
        "capo_resiliencehubv2.types.service_function_list.ServiceFunctionList"
    )
    """<p>The list of service functions.</p>"""
    next_token: NotRequired["capo_resiliencehubv2.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListServiceFunctionsResponse:
    out: ListServiceFunctionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("serviceFunctions") is not None:
        import capo_resiliencehubv2.types.service_function_list

        out["service_functions"] = (
            capo_resiliencehubv2.types.service_function_list._deserialize_json(
                data["serviceFunctions"]
            )
        )
    else:
        out["service_functions"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
