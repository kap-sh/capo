"""Generated from Smithy shape ``com.amazonaws.kms#ListGrantsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kms.types.boolean_type
    import capo_kms.types.grant_list
    import capo_kms.types.marker_type


class ListGrantsResponse(TypedDict, closed=True):
    grants: NotRequired["capo_kms.types.grant_list.GrantList"]
    """<p>A list of grants.</p>"""
    next_marker: NotRequired["capo_kms.types.marker_type.MarkerType"]
    """<p>When <code>Truncated</code> is true, this element is present and contains the value to use for the <code>Marker</code> parameter in a subsequent request.</p>"""
    truncated: "capo_kms.types.boolean_type.BooleanType"
    """<p>A flag that indicates whether there are more items in the list. When this value is true, the list in this response is truncated. To get more items, pass the value of the <code>NextMarker</code> element in this response to the <code>Marker</code> parameter in a subsequent request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListGrantsResponse:
    out: ListGrantsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Grants") is not None:
        import capo_kms.types.grant_list

        out["grants"] = capo_kms.types.grant_list._deserialize_aws_json_1_1(
            data["Grants"]
        )
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    if data.get("Truncated") is not None:
        out["truncated"] = data["Truncated"]
    else:
        out["truncated"] = False
    return out
