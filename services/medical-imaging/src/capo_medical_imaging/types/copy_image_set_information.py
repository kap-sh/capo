"""Generated from Smithy shape ``com.amazonaws.medicalimaging#CopyImageSetInformation``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medical_imaging.types.copy_destination_image_set
    import capo_medical_imaging.types.copy_source_image_set_information


class CopyImageSetInformation(TypedDict, closed=True):
    source_image_set: "capo_medical_imaging.types.copy_source_image_set_information.CopySourceImageSetInformation"
    """<p>The source image set.</p>"""
    destination_image_set: NotRequired[
        "capo_medical_imaging.types.copy_destination_image_set.CopyDestinationImageSet"
    ]
    """<p>The destination image set.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CopyImageSetInformation) -> dict:
    out: dict = {}
    import capo_medical_imaging.types.copy_source_image_set_information

    out["sourceImageSet"] = (
        capo_medical_imaging.types.copy_source_image_set_information._serialize_json(
            value["source_image_set"]
        )
    )
    if "destination_image_set" in value:
        import capo_medical_imaging.types.copy_destination_image_set

        out["destinationImageSet"] = (
            capo_medical_imaging.types.copy_destination_image_set._serialize_json(
                value["destination_image_set"]
            )
        )
    return out


def _redact_sensitive(value: CopyImageSetInformation) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "source_image_set" in value:
        import capo_medical_imaging.types.copy_source_image_set_information

        out["source_image_set"] = (
            capo_medical_imaging.types.copy_source_image_set_information._redact_sensitive(
                value["source_image_set"]
            )
        )
    return out
