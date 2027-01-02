"""Generated from Smithy shape ``com.amazonaws.macie2#ClassificationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__boolean
    import capo_macie2.types.__long
    import capo_macie2.types.__string
    import capo_macie2.types.classification_result_status
    import capo_macie2.types.custom_data_identifiers
    import capo_macie2.types.sensitive_data


class ClassificationResult(TypedDict, closed=True):
    additional_occurrences: NotRequired["capo_macie2.types.__boolean.__boolean"]
    """<p>Specifies whether Amazon Macie detected additional occurrences of sensitive data in the S3 object. A finding includes location data for a maximum of 15 occurrences of sensitive data.</p> <p>This value can help you determine whether to investigate additional occurrences of sensitive data in an object. You can do this by referring to the corresponding sensitive data discovery result for the finding (classificationDetails.detailedResultsLocation).</p>"""
    custom_data_identifiers: NotRequired[
        "capo_macie2.types.custom_data_identifiers.CustomDataIdentifiers"
    ]
    """<p>The custom data identifiers that detected the sensitive data and the number of occurrences of the data that they detected.</p>"""
    mime_type: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The type of content, as a MIME type, that the finding applies to. For example, application/gzip, for a GNU Gzip compressed archive file, or application/pdf, for an Adobe Portable Document Format file.</p>"""
    sensitive_data: NotRequired["capo_macie2.types.sensitive_data.SensitiveData"]
    """<p>The category, types, and number of occurrences of the sensitive data that produced the finding.</p>"""
    size_classified: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total size, in bytes, of the data that the finding applies to.</p>"""
    status: NotRequired[
        "capo_macie2.types.classification_result_status.ClassificationResultStatus"
    ]
    """<p>The status of the finding.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ClassificationResult:
    out: ClassificationResult = {}  # type: ignore[typeddict-item]
    if data.get("additionalOccurrences") is not None:
        out["additional_occurrences"] = data["additionalOccurrences"]
    if data.get("customDataIdentifiers") is not None:
        import capo_macie2.types.custom_data_identifiers

        out["custom_data_identifiers"] = (
            capo_macie2.types.custom_data_identifiers._deserialize_json(
                data["customDataIdentifiers"]
            )
        )
    if data.get("mimeType") is not None:
        out["mime_type"] = data["mimeType"]
    if data.get("sensitiveData") is not None:
        import capo_macie2.types.sensitive_data

        out["sensitive_data"] = capo_macie2.types.sensitive_data._deserialize_json(
            data["sensitiveData"]
        )
    if data.get("sizeClassified") is not None:
        out["size_classified"] = data["sizeClassified"]
    if data.get("status") is not None:
        import capo_macie2.types.classification_result_status

        out["status"] = (
            capo_macie2.types.classification_result_status._deserialize_json(
                data["status"]
            )
        )
    return out
