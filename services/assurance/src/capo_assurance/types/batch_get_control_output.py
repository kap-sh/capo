"""Generated from Smithy shape ``com.amazonaws.assurance#BatchGetControlOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.batch_get_control_error_list
    import capo_assurance.types.control_list


class BatchGetControlOutput(TypedDict, closed=True):
    controls: "capo_assurance.types.control_list.ControlList"
    """<p>The controls that were successfully retrieved.</p>"""
    errors: "capo_assurance.types.batch_get_control_error_list.BatchGetControlErrorList"
    """<p>The entries for requested controls that the operation could not return. Empty when the operation returned all of them; a request in which every control failed still succeeds.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: BatchGetControlOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.control_list

    out["controls"] = capo_assurance.types.control_list.serialize_cbor(
        value["controls"]
    )
    import capo_assurance.types.batch_get_control_error_list

    out["errors"] = capo_assurance.types.batch_get_control_error_list.serialize_cbor(
        value["errors"]
    )
    return out


def deserialize_cbor(data: dict) -> BatchGetControlOutput:
    out: BatchGetControlOutput = {}  # type: ignore[typeddict-item]
    if data.get("controls") is not None:
        import capo_assurance.types.control_list

        out["controls"] = capo_assurance.types.control_list.deserialize_cbor(
            data["controls"]
        )
    else:
        out["controls"] = []
    if data.get("errors") is not None:
        import capo_assurance.types.batch_get_control_error_list

        out["errors"] = (
            capo_assurance.types.batch_get_control_error_list.deserialize_cbor(
                data["errors"]
            )
        )
    else:
        out["errors"] = []
    return out
