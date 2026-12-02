"""Generated from Smithy shape ``com.amazonaws.assurance#ListFrameworksOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.framework_summary_list
    import capo_assurance.types.pagination_token


class ListFrameworksOutput(TypedDict, closed=True):
    frameworks: "capo_assurance.types.framework_summary_list.FrameworkSummaryList"
    """<p>The list of compliance frameworks.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListFrameworksOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.framework_summary_list

    out["frameworks"] = capo_assurance.types.framework_summary_list.serialize_cbor(
        value["frameworks"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListFrameworksOutput:
    out: ListFrameworksOutput = {}  # type: ignore[typeddict-item]
    if data.get("frameworks") is not None:
        import capo_assurance.types.framework_summary_list

        out["frameworks"] = (
            capo_assurance.types.framework_summary_list.deserialize_cbor(
                data["frameworks"]
            )
        )
    else:
        out["frameworks"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
