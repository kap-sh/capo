"""Generated from Smithy shape ``com.amazonaws.ssm#ListDocumentsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.document_identifier_list
    import capo_ssm.types.next_token


class ListDocumentsResult(TypedDict, closed=True):
    document_identifiers: NotRequired[
        "capo_ssm.types.document_identifier_list.DocumentIdentifierList"
    ]
    """<p>The names of the SSM documents.</p>"""
    next_token: NotRequired["capo_ssm.types.next_token.NextToken"]
    """<p>The token to use when requesting the next set of items. If there are no additional items to return, the string is empty.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListDocumentsResult:
    out: ListDocumentsResult = {}  # type: ignore[typeddict-item]
    if data.get("DocumentIdentifiers") is not None:
        import capo_ssm.types.document_identifier_list

        out["document_identifiers"] = (
            capo_ssm.types.document_identifier_list._deserialize_aws_json_1_1(
                data["DocumentIdentifiers"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
