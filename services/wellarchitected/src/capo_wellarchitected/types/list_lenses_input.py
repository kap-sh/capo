"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ListLensesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.lens_name
    import capo_wellarchitected.types.lens_status_type
    import capo_wellarchitected.types.lens_type
    import capo_wellarchitected.types.max_results
    import capo_wellarchitected.types.next_token


class ListLensesInput(TypedDict, closed=True):
    next_token: NotRequired["capo_wellarchitected.types.next_token.NextToken"]
    max_results: NotRequired["capo_wellarchitected.types.max_results.MaxResults"]
    lens_type: NotRequired["capo_wellarchitected.types.lens_type.LensType"]
    """<p>The type of lenses to be returned.</p>"""
    lens_status: NotRequired[
        "capo_wellarchitected.types.lens_status_type.LensStatusType"
    ]
    """<p>The status of lenses to be returned.</p>"""
    lens_name: NotRequired["capo_wellarchitected.types.lens_name.LensName"]


# --- restJson1 ser/de ---
def serialize_json(value: ListLensesInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListLensesInput:
    out: ListLensesInput = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("LensType") is not None:
        import capo_wellarchitected.types.lens_type

        out["lens_type"] = capo_wellarchitected.types.lens_type.deserialize_json(
            data["LensType"]
        )
    if data.get("LensStatus") is not None:
        import capo_wellarchitected.types.lens_status_type

        out["lens_status"] = (
            capo_wellarchitected.types.lens_status_type.deserialize_json(
                data["LensStatus"]
            )
        )
    if data.get("LensName") is not None:
        out["lens_name"] = data["LensName"]
    return out
