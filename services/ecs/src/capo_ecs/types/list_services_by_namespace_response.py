"""Generated from Smithy shape ``com.amazonaws.ecs#ListServicesByNamespaceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.string
    import capo_ecs.types.string_list


class ListServicesByNamespaceResponse(TypedDict, closed=True):
    service_arns: NotRequired["capo_ecs.types.string_list.StringList"]
    """<p>The list of full ARN entries for each service that's associated with the specified namespace.</p>"""
    next_token: NotRequired["capo_ecs.types.string.String"]
    """<p>The <code>nextToken</code> value to include in a future <code>ListServicesByNamespace</code> request. When the results of a <code>ListServicesByNamespace</code> request exceed <code>maxResults</code>, this value can be used to retrieve the next page of results. When there are no more results to return, this value is <code>null</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListServicesByNamespaceResponse:
    out: ListServicesByNamespaceResponse = {}  # type: ignore[typeddict-item]
    if data.get("serviceArns") is not None:
        import capo_ecs.types.string_list

        out["service_arns"] = capo_ecs.types.string_list._deserialize_aws_json_1_1(
            data["serviceArns"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
