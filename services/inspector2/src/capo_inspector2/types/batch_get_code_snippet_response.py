"""Generated from Smithy shape ``com.amazonaws.inspector2#BatchGetCodeSnippetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.code_snippet_error_list
    import capo_inspector2.types.code_snippet_result_list


class BatchGetCodeSnippetResponse(TypedDict, closed=True):
    code_snippet_results: NotRequired[
        "capo_inspector2.types.code_snippet_result_list.CodeSnippetResultList"
    ]
    """<p>The retrieved code snippets associated with the provided finding ARNs.</p>"""
    errors: NotRequired[
        "capo_inspector2.types.code_snippet_error_list.CodeSnippetErrorList"
    ]
    """<p>Any errors Amazon Inspector encountered while trying to retrieve the requested code snippets.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetCodeSnippetResponse:
    out: BatchGetCodeSnippetResponse = {}  # type: ignore[typeddict-item]
    if data.get("codeSnippetResults") is not None:
        import capo_inspector2.types.code_snippet_result_list

        out["code_snippet_results"] = (
            capo_inspector2.types.code_snippet_result_list._deserialize_json(
                data["codeSnippetResults"]
            )
        )
    if data.get("errors") is not None:
        import capo_inspector2.types.code_snippet_error_list

        out["errors"] = capo_inspector2.types.code_snippet_error_list._deserialize_json(
            data["errors"]
        )
    return out
