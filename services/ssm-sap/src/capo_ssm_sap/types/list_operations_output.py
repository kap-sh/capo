"""Generated from Smithy shape ``com.amazonaws.ssmsap#ListOperationsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.next_token
    import capo_ssm_sap.types.operation_list


class ListOperationsOutput(TypedDict, closed=True):
    operations: NotRequired["capo_ssm_sap.types.operation_list.OperationList"]
    """<p>List of operations performed by AWS Systems Manager for SAP.</p>"""
    next_token: NotRequired["capo_ssm_sap.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. This value is null when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListOperationsOutput:
    out: ListOperationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Operations") is not None:
        import capo_ssm_sap.types.operation_list

        out["operations"] = capo_ssm_sap.types.operation_list._deserialize_json(
            data["Operations"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
