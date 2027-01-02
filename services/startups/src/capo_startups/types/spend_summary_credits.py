"""Generated from Smithy shape ``com.amazonaws.startups#SpendSummaryCredits``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_startups.errors import DeserializationError
from capo_startups.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_startups.types.spend_summary_credits_result
    import capo_startups.types.spend_summary_error


class SpendSummaryCreditsResultMember(TypedDict, closed=True):
    result: "capo_startups.types.spend_summary_credits_result.SpendSummaryCreditsResult"


class SpendSummaryCreditsErrorMember(TypedDict, closed=True):
    error: "capo_startups.types.spend_summary_error.SpendSummaryError"


SpendSummaryCredits: TypeAlias = (
    SpendSummaryCreditsResultMember
    | SpendSummaryCreditsErrorMember
    | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> SpendSummaryCredits:
    if data.get("result") is not None:
        import capo_startups.types.spend_summary_credits_result

        return {
            "result": capo_startups.types.spend_summary_credits_result._deserialize_cbor(
                data["result"]
            )
        }
    elif data.get("error") is not None:
        import capo_startups.types.spend_summary_error

        return {
            "error": capo_startups.types.spend_summary_error._deserialize_cbor(
                data["error"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("SpendSummaryCredits: no recognized variant key")
