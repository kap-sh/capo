"""Generated from Smithy shape ``com.amazonaws.endusermessaging#ListAgreementAcceptancesOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_endusermessaging.types.agreement_acceptance_list
    import capo_endusermessaging.types.next_token


class ListAgreementAcceptancesOutput(TypedDict, closed=True):
    agreement_acceptances: (
        "capo_endusermessaging.types.agreement_acceptance_list.AgreementAcceptanceList"
    )
    """<p>The agreement acceptances in your account.</p>"""
    next_token: NotRequired["capo_endusermessaging.types.next_token.NextToken"]
    """<p>The token to retrieve the next page of results. This value is returned when more results are available, and is null when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAgreementAcceptancesOutput:
    out: ListAgreementAcceptancesOutput = {}  # type: ignore[typeddict-item]
    if data.get("agreementAcceptances") is not None:
        import capo_endusermessaging.types.agreement_acceptance_list

        out["agreement_acceptances"] = (
            capo_endusermessaging.types.agreement_acceptance_list._deserialize_json(
                data["agreementAcceptances"]
            )
        )
    else:
        out["agreement_acceptances"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(value: ListAgreementAcceptancesOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "agreement_acceptances" in value:
        import capo_endusermessaging.types.agreement_acceptance_list

        out["agreement_acceptances"] = (
            capo_endusermessaging.types.agreement_acceptance_list._redact_sensitive(
                value["agreement_acceptances"]
            )
        )
    return out
