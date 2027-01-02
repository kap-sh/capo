"""Generated from Smithy shape ``com.amazonaws.b2bi#InboundEdiOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_b2bi.types.x12_inbound_edi_options


class InboundEdiOptions(TypedDict, closed=True):
    x12: NotRequired["capo_b2bi.types.x12_inbound_edi_options.X12InboundEdiOptions"]
    """<p>A structure that contains X12-specific options for processing inbound X12 EDI files.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: InboundEdiOptions) -> dict:
    out: dict = {}
    if "x12" in value:
        import capo_b2bi.types.x12_inbound_edi_options

        out["x12"] = capo_b2bi.types.x12_inbound_edi_options._serialize_aws_json_1_0(
            value["x12"]
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> InboundEdiOptions:
    out: InboundEdiOptions = {}  # type: ignore[typeddict-item]
    if data.get("x12") is not None:
        import capo_b2bi.types.x12_inbound_edi_options

        out["x12"] = capo_b2bi.types.x12_inbound_edi_options._deserialize_aws_json_1_0(
            data["x12"]
        )
    return out
