"""Generated from Smithy shape ``com.amazonaws.coda#ListDelegationsOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.delegation_summary_list
    import capo_coda.types.next_token


class ListDelegationsOutput(TypedDict, closed=True):
    next_token: NotRequired["capo_coda.types.next_token.NextToken"]
    """<p>The pagination token to pass to the next request. This member is present only when more results are available.</p>"""
    delegations: "capo_coda.types.delegation_summary_list.DelegationSummaryList"
    """<p>A list of delegations.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListDelegationsOutput) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    import capo_coda.types.delegation_summary_list

    out["Delegations"] = capo_coda.types.delegation_summary_list.serialize_aws_json_1_0(
        value["delegations"]
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> ListDelegationsOutput:
    out: ListDelegationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Delegations") is not None:
        import capo_coda.types.delegation_summary_list

        out["delegations"] = (
            capo_coda.types.delegation_summary_list.deserialize_aws_json_1_0(
                data["Delegations"]
            )
        )
    else:
        out["delegations"] = []
    return out


def redact_sensitive(value: ListDelegationsOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "delegations" in value:
        import capo_coda.types.delegation_summary_list

        out["delegations"] = capo_coda.types.delegation_summary_list.redact_sensitive(
            value["delegations"]
        )
    return out
