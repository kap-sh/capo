"""Generated from Smithy shape ``com.amazonaws.textract#OutputAdditionalFileFormat``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_textract.types.state


class OutputAdditionalFileFormat(TypedDict, closed=True):
    state: "capo_textract.types.state.State"
    """<p>Set to <code>ENABLED</code> to produce an additional file format, or <code>DISABLED</code> to omit it.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: OutputAdditionalFileFormat) -> dict:
    out: dict = {}
    import capo_textract.types.state

    out["State"] = capo_textract.types.state.serialize_aws_json_1_1(value["state"])
    return out


def deserialize_aws_json_1_1(data: dict) -> OutputAdditionalFileFormat:
    out: OutputAdditionalFileFormat = {}  # type: ignore[typeddict-item]
    if data.get("State") is not None:
        import capo_textract.types.state

        out["state"] = capo_textract.types.state.deserialize_aws_json_1_1(data["State"])
    else:
        import typing

        out["state"] = typing.cast("capo_textract.types.state.State", "")
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OutputAdditionalFileFormat) -> dict:
    out: dict = {}
    import capo_textract.types.state

    out["State"] = capo_textract.types.state.serialize_cbor(value["state"])
    return out


def deserialize_cbor(data: dict) -> OutputAdditionalFileFormat:
    out: OutputAdditionalFileFormat = {}  # type: ignore[typeddict-item]
    if data.get("State") is not None:
        import capo_textract.types.state

        out["state"] = capo_textract.types.state.deserialize_cbor(data["State"])
    else:
        import typing

        out["state"] = typing.cast("capo_textract.types.state.State", "")
    return out
