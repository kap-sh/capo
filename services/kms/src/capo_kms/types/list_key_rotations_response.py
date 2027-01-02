"""Generated from Smithy shape ``com.amazonaws.kms#ListKeyRotationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kms.types.boolean_type
    import capo_kms.types.marker_type
    import capo_kms.types.rotations_list


class ListKeyRotationsResponse(TypedDict, closed=True):
    rotations: NotRequired["capo_kms.types.rotations_list.RotationsList"]
    """<p>A list of completed key material rotations. When the optional input parameter <code>IncludeKeyMaterial</code> is specified with a value of <code>ALL_KEY_MATERIAL</code>, this list includes the first key material and any imported key material pending rotation.</p>"""
    next_marker: NotRequired["capo_kms.types.marker_type.MarkerType"]
    """<p>When <code>Truncated</code> is true, this element is present and contains the value to use for the <code>Marker</code> parameter in a subsequent request.</p>"""
    truncated: "capo_kms.types.boolean_type.BooleanType"
    """<p>A flag that indicates whether there are more items in the list. When this value is true, the list in this response is truncated. To get more items, pass the value of the <code>NextMarker</code> element in this response to the <code>Marker</code> parameter in a subsequent request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListKeyRotationsResponse:
    out: ListKeyRotationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Rotations") is not None:
        import capo_kms.types.rotations_list

        out["rotations"] = capo_kms.types.rotations_list._deserialize_aws_json_1_1(
            data["Rotations"]
        )
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    if data.get("Truncated") is not None:
        out["truncated"] = data["Truncated"]
    else:
        out["truncated"] = False
    return out
