"""Generated from Smithy shape ``com.amazonaws.textract#SummarizationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_textract.types.state


class SummarizationConfiguration(TypedDict, closed=True):
    state: "capo_textract.types.state.State"
    """<p>Set to <code>ENABLED</code> to produce a summary, or <code>DISABLED</code> to omit it.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SummarizationConfiguration) -> dict:
    out: dict = {}
    import capo_textract.types.state

    out["State"] = capo_textract.types.state._serialize_aws_json_1_1(value["state"])
    return out


def _deserialize_aws_json_1_1(data: dict) -> SummarizationConfiguration:
    out: SummarizationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("State") is not None:
        import capo_textract.types.state

        out["state"] = capo_textract.types.state._deserialize_aws_json_1_1(
            data["State"]
        )
    else:
        import typing

        out["state"] = typing.cast("capo_textract.types.state.State", "")
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SummarizationConfiguration) -> dict:
    out: dict = {}
    import capo_textract.types.state

    out["State"] = capo_textract.types.state._serialize_cbor(value["state"])
    return out


def _deserialize_cbor(data: dict) -> SummarizationConfiguration:
    out: SummarizationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("State") is not None:
        import capo_textract.types.state

        out["state"] = capo_textract.types.state._deserialize_cbor(data["State"])
    else:
        import typing

        out["state"] = typing.cast("capo_textract.types.state.State", "")
    return out
