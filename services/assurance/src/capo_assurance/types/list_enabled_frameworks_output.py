"""Generated from Smithy shape ``com.amazonaws.assurance#ListEnabledFrameworksOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.enabled_framework_summary_list
    import capo_assurance.types.pagination_token


class ListEnabledFrameworksOutput(TypedDict, closed=True):
    enabled_frameworks: "capo_assurance.types.enabled_framework_summary_list.EnabledFrameworkSummaryList"
    """<p>The compliance frameworks that are enabled.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListEnabledFrameworksOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.enabled_framework_summary_list

    out["enabledFrameworks"] = (
        capo_assurance.types.enabled_framework_summary_list.serialize_cbor(
            value["enabled_frameworks"]
        )
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListEnabledFrameworksOutput:
    out: ListEnabledFrameworksOutput = {}  # type: ignore[typeddict-item]
    if data.get("enabledFrameworks") is not None:
        import capo_assurance.types.enabled_framework_summary_list

        out["enabled_frameworks"] = (
            capo_assurance.types.enabled_framework_summary_list.deserialize_cbor(
                data["enabledFrameworks"]
            )
        )
    else:
        out["enabled_frameworks"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
