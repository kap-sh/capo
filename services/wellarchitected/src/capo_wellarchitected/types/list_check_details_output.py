"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ListCheckDetailsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.check_details
    import capo_wellarchitected.types.next_token


class ListCheckDetailsOutput(TypedDict, closed=True):
    check_details: NotRequired["capo_wellarchitected.types.check_details.CheckDetails"]
    """<p>The details about the Trusted Advisor checks related to the Well-Architected best practice.</p>"""
    next_token: NotRequired["capo_wellarchitected.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCheckDetailsOutput:
    out: ListCheckDetailsOutput = {}  # type: ignore[typeddict-item]
    if data.get("CheckDetails") is not None:
        import capo_wellarchitected.types.check_details

        out["check_details"] = (
            capo_wellarchitected.types.check_details._deserialize_json(
                data["CheckDetails"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
