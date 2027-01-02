"""Generated from Smithy shape ``com.amazonaws.backup#ListFrameworksOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.framework_list
    import capo_backup.types.string


class ListFrameworksOutput(TypedDict, closed=True):
    frameworks: NotRequired["capo_backup.types.framework_list.FrameworkList"]
    """<p>The frameworks with details for each framework, including the framework name, Amazon Resource Name (ARN), description, number of controls, creation time, and deployment status.</p>"""
    next_token: NotRequired["capo_backup.types.string.string"]
    """<p>An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListFrameworksOutput:
    out: ListFrameworksOutput = {}  # type: ignore[typeddict-item]
    if data.get("Frameworks") is not None:
        import capo_backup.types.framework_list

        out["frameworks"] = capo_backup.types.framework_list._deserialize_json(
            data["Frameworks"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
