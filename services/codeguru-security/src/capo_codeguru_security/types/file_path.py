"""Generated from Smithy shape ``com.amazonaws.codegurusecurity#FilePath``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeguru_security.types.code_snippet


class FilePath(TypedDict, closed=True):
    name: NotRequired["str"]
    """<p>The name of the file.</p>"""
    path: NotRequired["str"]
    """<p>The path to the resource with the security vulnerability.</p>"""
    start_line: NotRequired["int"]
    """<p>The first line number of the code snippet where the security vulnerability appears in your code.</p>"""
    end_line: NotRequired["int"]
    """<p>The last line number of the code snippet where the security vulnerability appears in your code.</p>"""
    code_snippet: NotRequired["capo_codeguru_security.types.code_snippet.CodeSnippet"]
    """<p>A list of <code>CodeLine</code> objects that describe where the security vulnerability appears in your code.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FilePath:
    out: FilePath = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("path") is not None:
        out["path"] = data["path"]
    if data.get("startLine") is not None:
        out["start_line"] = data["startLine"]
    if data.get("endLine") is not None:
        out["end_line"] = data["endLine"]
    if data.get("codeSnippet") is not None:
        import capo_codeguru_security.types.code_snippet

        out["code_snippet"] = (
            capo_codeguru_security.types.code_snippet._deserialize_json(
                data["codeSnippet"]
            )
        )
    return out
