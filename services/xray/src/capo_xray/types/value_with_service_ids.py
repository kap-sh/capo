"""Generated from Smithy shape ``com.amazonaws.xray#ValueWithServiceIds``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.annotation_value
    import capo_xray.types.service_ids


class ValueWithServiceIds(TypedDict, closed=True):
    annotation_value: NotRequired["capo_xray.types.annotation_value.AnnotationValue"]
    """<p>Values of the annotation.</p>"""
    service_ids: NotRequired["capo_xray.types.service_ids.ServiceIds"]
    """<p>Services to which the annotation applies.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ValueWithServiceIds:
    out: ValueWithServiceIds = {}  # type: ignore[typeddict-item]
    if data.get("AnnotationValue") is not None:
        import capo_xray.types.annotation_value

        out["annotation_value"] = capo_xray.types.annotation_value._deserialize_json(
            data["AnnotationValue"]
        )
    if data.get("ServiceIds") is not None:
        import capo_xray.types.service_ids

        out["service_ids"] = capo_xray.types.service_ids._deserialize_json(
            data["ServiceIds"]
        )
    return out
