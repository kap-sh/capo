"""Generated from Smithy shape ``com.amazonaws.ecs#ListAttributesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.attributes
    import capo_ecs.types.string


class ListAttributesResponse(TypedDict, closed=True):
    attributes: NotRequired["capo_ecs.types.attributes.Attributes"]
    """<p>A list of attribute objects that meet the criteria of the request.</p>"""
    next_token: NotRequired["capo_ecs.types.string.String"]
    """<p>The <code>nextToken</code> value to include in a future <code>ListAttributes</code> request. When the results of a <code>ListAttributes</code> request exceed <code>maxResults</code>, this value can be used to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListAttributesResponse:
    out: ListAttributesResponse = {}  # type: ignore[typeddict-item]
    if data.get("attributes") is not None:
        import capo_ecs.types.attributes

        out["attributes"] = capo_ecs.types.attributes._deserialize_aws_json_1_1(
            data["attributes"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
