"""Generated from Smithy shape ``com.amazonaws.glue#OffsetConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_glue.errors import DeserializationError

if TYPE_CHECKING:
    import capo_glue.types.extracted_parameter


class OffsetConfiguration(TypedDict, closed=True):
    offset_parameter: "capo_glue.types.extracted_parameter.ExtractedParameter"
    """<p>The parameter name used to specify the starting position or offset for retrieving results.</p>"""
    limit_parameter: "capo_glue.types.extracted_parameter.ExtractedParameter"
    """<p>The parameter name used to specify the maximum number of results to return per page.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OffsetConfiguration) -> dict:
    out: dict = {}
    import capo_glue.types.extracted_parameter

    out["OffsetParameter"] = (
        capo_glue.types.extracted_parameter._serialize_aws_json_1_1(
            value["offset_parameter"]
        )
    )
    import capo_glue.types.extracted_parameter

    out["LimitParameter"] = capo_glue.types.extracted_parameter._serialize_aws_json_1_1(
        value["limit_parameter"]
    )
    return out


def _deserialize_aws_json_1_1(data: dict) -> OffsetConfiguration:
    out: OffsetConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("OffsetParameter") is not None:
        import capo_glue.types.extracted_parameter

        out["offset_parameter"] = (
            capo_glue.types.extracted_parameter._deserialize_aws_json_1_1(
                data["OffsetParameter"]
            )
        )
    else:
        raise DeserializationError("OffsetConfiguration.offset_parameter required")
    if data.get("LimitParameter") is not None:
        import capo_glue.types.extracted_parameter

        out["limit_parameter"] = (
            capo_glue.types.extracted_parameter._deserialize_aws_json_1_1(
                data["LimitParameter"]
            )
        )
    else:
        raise DeserializationError("OffsetConfiguration.limit_parameter required")
    return out
