"""Generated from Smithy shape ``com.amazonaws.endusermessaging#ListAgreementsOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_endusermessaging.types.agreement_list
    import capo_endusermessaging.types.next_token


class ListAgreementsOutput(TypedDict, closed=True):
    agreements: "capo_endusermessaging.types.agreement_list.AgreementList"
    """<p>The agreements.</p>"""
    next_token: NotRequired["capo_endusermessaging.types.next_token.NextToken"]
    """<p>The token to retrieve the next page of results. This value is returned when more results are available, and is null when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListAgreementsOutput) -> dict:
    out: dict = {}
    import capo_endusermessaging.types.agreement_list

    out["agreements"] = capo_endusermessaging.types.agreement_list.serialize_json(
        value["agreements"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListAgreementsOutput:
    out: ListAgreementsOutput = {}  # type: ignore[typeddict-item]
    if data.get("agreements") is not None:
        import capo_endusermessaging.types.agreement_list

        out["agreements"] = capo_endusermessaging.types.agreement_list.deserialize_json(
            data["agreements"]
        )
    else:
        out["agreements"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def redact_sensitive(value: ListAgreementsOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "agreements" in value:
        import capo_endusermessaging.types.agreement_list

        out["agreements"] = capo_endusermessaging.types.agreement_list.redact_sensitive(
            value["agreements"]
        )
    return out
