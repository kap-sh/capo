"""Generated from Smithy shape ``com.amazonaws.ssmsap#ListDatabasesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.database_summary_list
    import capo_ssm_sap.types.next_token


class ListDatabasesOutput(TypedDict, closed=True):
    databases: NotRequired[
        "capo_ssm_sap.types.database_summary_list.DatabaseSummaryList"
    ]
    """<p>The SAP HANA databases of an application.</p>"""
    next_token: NotRequired["capo_ssm_sap.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. This value is null when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDatabasesOutput:
    out: ListDatabasesOutput = {}  # type: ignore[typeddict-item]
    if data.get("Databases") is not None:
        import capo_ssm_sap.types.database_summary_list

        out["databases"] = capo_ssm_sap.types.database_summary_list._deserialize_json(
            data["Databases"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
