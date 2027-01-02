"""Generated from Smithy shape ``com.amazonaws.medicalimaging#ListImageSetVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medical_imaging.types.image_set_properties_list
    import capo_medical_imaging.types.next_token


class ListImageSetVersionsResponse(TypedDict, closed=True):
    image_set_properties_list: (
        "capo_medical_imaging.types.image_set_properties_list.ImageSetPropertiesList"
    )
    """<p>Lists all properties associated with an image set.</p>"""
    next_token: NotRequired["capo_medical_imaging.types.next_token.NextToken"]
    """<p>The pagination token used to retrieve the list of image set versions on the next page.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListImageSetVersionsResponse:
    out: ListImageSetVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("imageSetPropertiesList") is not None:
        import capo_medical_imaging.types.image_set_properties_list

        out["image_set_properties_list"] = (
            capo_medical_imaging.types.image_set_properties_list._deserialize_json(
                data["imageSetPropertiesList"]
            )
        )
    else:
        out["image_set_properties_list"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
