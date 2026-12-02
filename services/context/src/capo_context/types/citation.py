"""Generated from Smithy shape ``com.amazonaws.context#Citation``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.reference_list


class Citation(TypedDict, closed=True):
    start_index: "int"
    """<p>The character offset in <code>answer</code> where the cited span begins.</p>"""
    end_index: "int"
    """<p>The character offset in <code>answer</code> where the cited span ends (exclusive).</p>"""
    references: "capo_context.types.reference_list.ReferenceList"
    """<p>The entities in retrievedContext that support the span, referenced by identity.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: Citation) -> dict:
    out: dict = {}
    out["startIndex"] = value["start_index"]
    out["endIndex"] = value["end_index"]
    import capo_context.types.reference_list

    out["references"] = capo_context.types.reference_list.serialize_cbor(
        value["references"]
    )
    return out


def deserialize_cbor(data: dict) -> Citation:
    out: Citation = {}  # type: ignore[typeddict-item]
    if data.get("startIndex") is not None:
        out["start_index"] = data["startIndex"]
    else:
        out["start_index"] = 0
    if data.get("endIndex") is not None:
        out["end_index"] = data["endIndex"]
    else:
        out["end_index"] = 0
    if data.get("references") is not None:
        import capo_context.types.reference_list

        out["references"] = capo_context.types.reference_list.deserialize_cbor(
            data["references"]
        )
    else:
        out["references"] = []
    return out
