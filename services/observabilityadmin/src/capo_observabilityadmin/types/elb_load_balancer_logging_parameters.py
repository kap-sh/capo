"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#ELBLoadBalancerLoggingParameters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.output_format


class ELBLoadBalancerLoggingParameters(TypedDict, closed=True):
    output_format: NotRequired[
        "capo_observabilityadmin.types.output_format.OutputFormat"
    ]
    """<p> The format for ELB access log entries (plain text or JSON format). </p>"""
    field_delimiter: NotRequired["str"]
    """<p> The delimiter character used to separate fields in ELB access log entries when using plain text format. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ELBLoadBalancerLoggingParameters) -> dict:
    out: dict = {}
    if "output_format" in value:
        import capo_observabilityadmin.types.output_format

        out["OutputFormat"] = (
            capo_observabilityadmin.types.output_format._serialize_json(
                value["output_format"]
            )
        )
    if "field_delimiter" in value:
        out["FieldDelimiter"] = value["field_delimiter"]
    return out


def _deserialize_json(data: dict) -> ELBLoadBalancerLoggingParameters:
    out: ELBLoadBalancerLoggingParameters = {}  # type: ignore[typeddict-item]
    if data.get("OutputFormat") is not None:
        import capo_observabilityadmin.types.output_format

        out["output_format"] = (
            capo_observabilityadmin.types.output_format._deserialize_json(
                data["OutputFormat"]
            )
        )
    if data.get("FieldDelimiter") is not None:
        out["field_delimiter"] = data["FieldDelimiter"]
    return out
