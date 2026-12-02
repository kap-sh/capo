"""Generated from Smithy shape ``com.amazonaws.assurance#ListEnvironmentsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.environment_summary_list
    import capo_assurance.types.pagination_token


class ListEnvironmentsOutput(TypedDict, closed=True):
    environments: "capo_assurance.types.environment_summary_list.EnvironmentSummaryList"
    """<p>The list of environments.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListEnvironmentsOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.environment_summary_list

    out["environments"] = capo_assurance.types.environment_summary_list.serialize_cbor(
        value["environments"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListEnvironmentsOutput:
    out: ListEnvironmentsOutput = {}  # type: ignore[typeddict-item]
    if data.get("environments") is not None:
        import capo_assurance.types.environment_summary_list

        out["environments"] = (
            capo_assurance.types.environment_summary_list.deserialize_cbor(
                data["environments"]
            )
        )
    else:
        out["environments"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
