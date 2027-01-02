"""Generated from Smithy shape ``com.amazonaws.appsync#BadRequestDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.code_errors


class BadRequestDetail(TypedDict, closed=True):
    code_errors: NotRequired["capo_appsync.types.code_errors.CodeErrors"]
    """<p>Contains the list of errors in the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BadRequestDetail:
    out: BadRequestDetail = {}  # type: ignore[typeddict-item]
    if data.get("codeErrors") is not None:
        import capo_appsync.types.code_errors

        out["code_errors"] = capo_appsync.types.code_errors._deserialize_json(
            data["codeErrors"]
        )
    return out
