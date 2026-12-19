"""Generated from Smithy shape ``com.amazonaws.coda#ListCapabilitiesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.capability_summary_list
    import capo_coda.types.next_token


class ListCapabilitiesOutput(TypedDict, closed=True):
    next_token: NotRequired["capo_coda.types.next_token.NextToken"]
    """<p>The pagination token to pass to the next request. This member is present only when more results are available.</p>"""
    capabilities: "capo_coda.types.capability_summary_list.CapabilitySummaryList"
    """<p>A list of capabilities.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListCapabilitiesOutput) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    import capo_coda.types.capability_summary_list

    out["Capabilities"] = (
        capo_coda.types.capability_summary_list.serialize_aws_json_1_0(
            value["capabilities"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> ListCapabilitiesOutput:
    out: ListCapabilitiesOutput = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Capabilities") is not None:
        import capo_coda.types.capability_summary_list

        out["capabilities"] = (
            capo_coda.types.capability_summary_list.deserialize_aws_json_1_0(
                data["Capabilities"]
            )
        )
    else:
        out["capabilities"] = []
    return out
