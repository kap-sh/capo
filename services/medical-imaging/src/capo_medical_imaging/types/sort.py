"""Generated from Smithy shape ``com.amazonaws.medicalimaging#Sort``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_medical_imaging.types.sort_field
    import capo_medical_imaging.types.sort_order


class Sort(TypedDict, closed=True):
    sort_order: "capo_medical_imaging.types.sort_order.SortOrder"
    """<p>The sort order for search criteria.</p>"""
    sort_field: "capo_medical_imaging.types.sort_field.SortField"
    """<p>The sort field for search criteria.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Sort) -> dict:
    out: dict = {}
    import capo_medical_imaging.types.sort_order

    out["sortOrder"] = capo_medical_imaging.types.sort_order._serialize_json(
        value["sort_order"]
    )
    import capo_medical_imaging.types.sort_field

    out["sortField"] = capo_medical_imaging.types.sort_field._serialize_json(
        value["sort_field"]
    )
    return out


def _deserialize_json(data: dict) -> Sort:
    out: Sort = {}  # type: ignore[typeddict-item]
    if data.get("sortOrder") is not None:
        import capo_medical_imaging.types.sort_order

        out["sort_order"] = capo_medical_imaging.types.sort_order._deserialize_json(
            data["sortOrder"]
        )
    else:
        import typing

        out["sort_order"] = typing.cast(
            "capo_medical_imaging.types.sort_order.SortOrder", ""
        )
    if data.get("sortField") is not None:
        import capo_medical_imaging.types.sort_field

        out["sort_field"] = capo_medical_imaging.types.sort_field._deserialize_json(
            data["sortField"]
        )
    else:
        import typing

        out["sort_field"] = typing.cast(
            "capo_medical_imaging.types.sort_field.SortField", ""
        )
    return out
