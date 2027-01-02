"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#ListTestSetRecordsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.next_token
    import capo_lex_models_v2.types.test_set_turn_record_list


class ListTestSetRecordsResponse(TypedDict, closed=True):
    test_set_records: NotRequired[
        "capo_lex_models_v2.types.test_set_turn_record_list.TestSetTurnRecordList"
    ]
    """<p>The list of records from the test set.</p>"""
    next_token: NotRequired["capo_lex_models_v2.types.next_token.NextToken"]
    """<p>A token that indicates whether there are more records to return in a response to the ListTestSetRecords operation. If the nextToken field is present, you send the contents as the nextToken parameter of a ListTestSetRecords operation request to get the next page of records.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTestSetRecordsResponse:
    out: ListTestSetRecordsResponse = {}  # type: ignore[typeddict-item]
    if data.get("testSetRecords") is not None:
        import capo_lex_models_v2.types.test_set_turn_record_list

        out["test_set_records"] = (
            capo_lex_models_v2.types.test_set_turn_record_list._deserialize_json(
                data["testSetRecords"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
