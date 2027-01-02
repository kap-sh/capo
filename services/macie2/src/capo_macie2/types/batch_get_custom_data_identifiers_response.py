"""Generated from Smithy shape ``com.amazonaws.macie2#BatchGetCustomDataIdentifiersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__list_of__string
    import capo_macie2.types.__list_of_batch_get_custom_data_identifier_summary


class BatchGetCustomDataIdentifiersResponse(TypedDict, closed=True):
    custom_data_identifiers: NotRequired[
        "capo_macie2.types.__list_of_batch_get_custom_data_identifier_summary.__listOfBatchGetCustomDataIdentifierSummary"
    ]
    """<p>An array of objects, one for each custom data identifier that matches the criteria specified in the request.</p>"""
    not_found_identifier_ids: NotRequired[
        "capo_macie2.types.__list_of__string.__listOf__string"
    ]
    """<p>An array of custom data identifier IDs, one for each custom data identifier that was specified in the request but doesn't correlate to an existing custom data identifier.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetCustomDataIdentifiersResponse:
    out: BatchGetCustomDataIdentifiersResponse = {}  # type: ignore[typeddict-item]
    if data.get("customDataIdentifiers") is not None:
        import capo_macie2.types.__list_of_batch_get_custom_data_identifier_summary

        out["custom_data_identifiers"] = (
            capo_macie2.types.__list_of_batch_get_custom_data_identifier_summary._deserialize_json(
                data["customDataIdentifiers"]
            )
        )
    if data.get("notFoundIdentifierIds") is not None:
        import capo_macie2.types.__list_of__string

        out["not_found_identifier_ids"] = (
            capo_macie2.types.__list_of__string._deserialize_json(
                data["notFoundIdentifierIds"]
            )
        )
    return out
