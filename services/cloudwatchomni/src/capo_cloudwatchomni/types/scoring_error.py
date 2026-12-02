"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ScoringError``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.scoring_error_code


class ScoringError(TypedDict, closed=True):
    code: "capo_cloudwatchomni.types.scoring_error_code.ScoringErrorCode"
    """The reason the evaluator produced no result."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ScoringError) -> dict:
    out: dict = {}
    import capo_cloudwatchomni.types.scoring_error_code

    out["code"] = capo_cloudwatchomni.types.scoring_error_code.serialize_cbor(
        value["code"]
    )
    return out


def deserialize_cbor(data: dict) -> ScoringError:
    out: ScoringError = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        import capo_cloudwatchomni.types.scoring_error_code

        out["code"] = capo_cloudwatchomni.types.scoring_error_code.deserialize_cbor(
            data["code"]
        )
    else:
        import typing

        out["code"] = typing.cast(
            "capo_cloudwatchomni.types.scoring_error_code.ScoringErrorCode", ""
        )
    return out
