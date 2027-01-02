"""Generated from Smithy shape ``com.amazonaws.resourceexplorer2#BatchGetViewOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_explorer_2.types.batch_get_view_errors
    import capo_resource_explorer_2.types.view_list


class BatchGetViewOutput(TypedDict, closed=True):
    views: NotRequired["capo_resource_explorer_2.types.view_list.ViewList"]
    """<p>A structure with a list of objects with details for each of the specified views.</p>"""
    errors: NotRequired[
        "capo_resource_explorer_2.types.batch_get_view_errors.BatchGetViewErrors"
    ]
    """<p>If any of the specified ARNs result in an error, then this structure describes the error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetViewOutput:
    out: BatchGetViewOutput = {}  # type: ignore[typeddict-item]
    if data.get("Views") is not None:
        import capo_resource_explorer_2.types.view_list

        out["views"] = capo_resource_explorer_2.types.view_list._deserialize_json(
            data["Views"]
        )
    if data.get("Errors") is not None:
        import capo_resource_explorer_2.types.batch_get_view_errors

        out["errors"] = (
            capo_resource_explorer_2.types.batch_get_view_errors._deserialize_json(
                data["Errors"]
            )
        )
    return out


def _redact_sensitive(value: BatchGetViewOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "views" in value:
        import capo_resource_explorer_2.types.view_list

        out["views"] = capo_resource_explorer_2.types.view_list._redact_sensitive(
            value["views"]
        )
    return out
