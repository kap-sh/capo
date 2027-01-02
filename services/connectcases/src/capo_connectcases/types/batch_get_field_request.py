"""Generated from Smithy shape ``com.amazonaws.connectcases#BatchGetFieldRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcases.types.batch_get_field_identifier_list
    import capo_connectcases.types.domain_id


class BatchGetFieldRequest(TypedDict, closed=True):
    domain_id: "capo_connectcases.types.domain_id.DomainId"
    """<p>The unique identifier of the Cases domain. </p>"""
    fields: "capo_connectcases.types.batch_get_field_identifier_list.BatchGetFieldIdentifierList"
    """<p>A list of unique field identifiers. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetFieldRequest) -> dict:
    out: dict = {}
    import capo_connectcases.types.batch_get_field_identifier_list

    out["fields"] = (
        capo_connectcases.types.batch_get_field_identifier_list._serialize_json(
            value["fields"]
        )
    )
    return out
