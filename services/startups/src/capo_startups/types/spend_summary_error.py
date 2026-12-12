"""Generated from Smithy shape ``com.amazonaws.startups#SpendSummaryError``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_startups.types.spend_summary_error_code
    import capo_startups.types.spend_summary_error_message


class SpendSummaryError(TypedDict, closed=True):
    code: "capo_startups.types.spend_summary_error_code.SpendSummaryErrorCode"
    message: "capo_startups.types.spend_summary_error_message.SpendSummaryErrorMessage"


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SpendSummaryError) -> dict:
    out: dict = {}
    import capo_startups.types.spend_summary_error_code

    out["code"] = capo_startups.types.spend_summary_error_code.serialize_cbor(
        value["code"]
    )
    out["message"] = value["message"]
    return out


def deserialize_cbor(data: dict) -> SpendSummaryError:
    out: SpendSummaryError = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        import capo_startups.types.spend_summary_error_code

        out["code"] = capo_startups.types.spend_summary_error_code.deserialize_cbor(
            data["code"]
        )
    else:
        import typing

        out["code"] = typing.cast(
            "capo_startups.types.spend_summary_error_code.SpendSummaryErrorCode", ""
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out
