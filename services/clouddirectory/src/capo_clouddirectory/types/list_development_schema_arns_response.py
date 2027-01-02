"""Generated from Smithy shape ``com.amazonaws.clouddirectory#ListDevelopmentSchemaArnsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.arns
    import capo_clouddirectory.types.next_token


class ListDevelopmentSchemaArnsResponse(TypedDict, closed=True):
    schema_arns: NotRequired["capo_clouddirectory.types.arns.Arns"]
    """<p>The ARNs of retrieved development schemas.</p>"""
    next_token: NotRequired["capo_clouddirectory.types.next_token.NextToken"]
    """<p>The pagination token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDevelopmentSchemaArnsResponse:
    out: ListDevelopmentSchemaArnsResponse = {}  # type: ignore[typeddict-item]
    if data.get("SchemaArns") is not None:
        import capo_clouddirectory.types.arns

        out["schema_arns"] = capo_clouddirectory.types.arns._deserialize_json(
            data["SchemaArns"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
