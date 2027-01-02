"""Generated from Smithy shape ``com.amazonaws.b2bi#X12AdvancedOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_b2bi.types.x12_split_options
    import capo_b2bi.types.x12_validation_options


class X12AdvancedOptions(TypedDict, closed=True):
    split_options: NotRequired["capo_b2bi.types.x12_split_options.X12SplitOptions"]
    """<p>Specifies options for splitting X12 EDI files. These options control how large X12 files are divided into smaller, more manageable units.</p>"""
    validation_options: NotRequired[
        "capo_b2bi.types.x12_validation_options.X12ValidationOptions"
    ]
    """<p>Specifies validation options for X12 EDI processing. These options control how validation rules are applied during EDI document processing, including custom validation rules for element length constraints, code list validations, and element requirement checks.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: X12AdvancedOptions) -> dict:
    out: dict = {}
    if "split_options" in value:
        import capo_b2bi.types.x12_split_options

        out["splitOptions"] = capo_b2bi.types.x12_split_options._serialize_aws_json_1_0(
            value["split_options"]
        )
    if "validation_options" in value:
        import capo_b2bi.types.x12_validation_options

        out["validationOptions"] = (
            capo_b2bi.types.x12_validation_options._serialize_aws_json_1_0(
                value["validation_options"]
            )
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> X12AdvancedOptions:
    out: X12AdvancedOptions = {}  # type: ignore[typeddict-item]
    if data.get("splitOptions") is not None:
        import capo_b2bi.types.x12_split_options

        out["split_options"] = (
            capo_b2bi.types.x12_split_options._deserialize_aws_json_1_0(
                data["splitOptions"]
            )
        )
    if data.get("validationOptions") is not None:
        import capo_b2bi.types.x12_validation_options

        out["validation_options"] = (
            capo_b2bi.types.x12_validation_options._deserialize_aws_json_1_0(
                data["validationOptions"]
            )
        )
    return out
