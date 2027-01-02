"""Generated from Smithy shape ``com.amazonaws.macie2#GetClassificationExportConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.classification_export_configuration


class GetClassificationExportConfigurationResponse(TypedDict, closed=True):
    configuration: NotRequired[
        "capo_macie2.types.classification_export_configuration.ClassificationExportConfiguration"
    ]
    """<p>The location where data classification results are stored, and the encryption settings that are used when storing results in that location.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetClassificationExportConfigurationResponse:
    out: GetClassificationExportConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("configuration") is not None:
        import capo_macie2.types.classification_export_configuration

        out["configuration"] = (
            capo_macie2.types.classification_export_configuration._deserialize_json(
                data["configuration"]
            )
        )
    return out
