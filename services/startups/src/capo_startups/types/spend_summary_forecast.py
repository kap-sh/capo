"""Generated from Smithy shape ``com.amazonaws.startups#SpendSummaryForecast``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_startups.errors import DeserializationError, SerializationError
from capo_startups.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_startups.types.spend_summary_error
    import capo_startups.types.spend_summary_forecast_result


class SpendSummaryForecastResultMember(TypedDict, closed=True):
    result: (
        "capo_startups.types.spend_summary_forecast_result.SpendSummaryForecastResult"
    )


class SpendSummaryForecastErrorMember(TypedDict, closed=True):
    error: "capo_startups.types.spend_summary_error.SpendSummaryError"


SpendSummaryForecast: TypeAlias = (
    SpendSummaryForecastResultMember
    | SpendSummaryForecastErrorMember
    | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SpendSummaryForecast) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SpendSummaryForecast: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "result" in value:
        import capo_startups.types.spend_summary_forecast_result

        return {
            "result": capo_startups.types.spend_summary_forecast_result.serialize_cbor(
                value["result"]
            )
        }
    elif "error" in value:
        import capo_startups.types.spend_summary_error

        return {
            "error": capo_startups.types.spend_summary_error.serialize_cbor(
                value["error"]
            )
        }
    else:
        raise SerializationError("SpendSummaryForecast: no variant present")


def deserialize_cbor(data: dict) -> SpendSummaryForecast:
    if data.get("result") is not None:
        import capo_startups.types.spend_summary_forecast_result

        return {
            "result": capo_startups.types.spend_summary_forecast_result.deserialize_cbor(
                data["result"]
            )
        }
    elif data.get("error") is not None:
        import capo_startups.types.spend_summary_error

        return {
            "error": capo_startups.types.spend_summary_error.deserialize_cbor(
                data["error"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("SpendSummaryForecast: no recognized variant key")
