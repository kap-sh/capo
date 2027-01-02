"""Generated from Smithy shape ``com.amazonaws.macie2#PutClassificationExportConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.classification_export_configuration


class PutClassificationExportConfigurationRequest(TypedDict, closed=True):
    configuration: NotRequired[
        "capo_macie2.types.classification_export_configuration.ClassificationExportConfiguration"
    ]
    """<p>The location to store data classification results in, and the encryption settings to use when storing results in that location.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutClassificationExportConfigurationRequest) -> dict:
    out: dict = {}
    if "configuration" in value:
        import capo_macie2.types.classification_export_configuration

        out["configuration"] = (
            capo_macie2.types.classification_export_configuration._serialize_json(
                value["configuration"]
            )
        )
    return out
