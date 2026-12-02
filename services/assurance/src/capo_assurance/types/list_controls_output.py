"""Generated from Smithy shape ``com.amazonaws.assurance#ListControlsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.control_summary_list
    import capo_assurance.types.pagination_token


class ListControlsOutput(TypedDict, closed=True):
    controls: "capo_assurance.types.control_summary_list.ControlSummaryList"
    """<p>The leaf controls in the requested control group, for this page of results.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListControlsOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.control_summary_list

    out["controls"] = capo_assurance.types.control_summary_list.serialize_cbor(
        value["controls"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListControlsOutput:
    out: ListControlsOutput = {}  # type: ignore[typeddict-item]
    if data.get("controls") is not None:
        import capo_assurance.types.control_summary_list

        out["controls"] = capo_assurance.types.control_summary_list.deserialize_cbor(
            data["controls"]
        )
    else:
        out["controls"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
