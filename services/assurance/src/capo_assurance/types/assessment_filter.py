"""Generated from Smithy shape ``com.amazonaws.assurance#AssessmentFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.assessment_filter_name
    import capo_assurance.types.filter_value_list


class AssessmentFilter(TypedDict, closed=True):
    name: "capo_assurance.types.assessment_filter_name.AssessmentFilterName"
    """<p>The assessment attribute to match on.</p>"""
    values: "capo_assurance.types.filter_value_list.FilterValueList"
    """<p>The values to match the attribute against, compared for exact equality.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AssessmentFilter) -> dict:
    out: dict = {}
    import capo_assurance.types.assessment_filter_name

    out["name"] = capo_assurance.types.assessment_filter_name.serialize_cbor(
        value["name"]
    )
    import capo_assurance.types.filter_value_list

    out["values"] = capo_assurance.types.filter_value_list.serialize_cbor(
        value["values"]
    )
    return out


def deserialize_cbor(data: dict) -> AssessmentFilter:
    out: AssessmentFilter = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        import capo_assurance.types.assessment_filter_name

        out["name"] = capo_assurance.types.assessment_filter_name.deserialize_cbor(
            data["name"]
        )
    else:
        import typing

        out["name"] = typing.cast(
            "capo_assurance.types.assessment_filter_name.AssessmentFilterName", ""
        )
    if data.get("values") is not None:
        import capo_assurance.types.filter_value_list

        out["values"] = capo_assurance.types.filter_value_list.deserialize_cbor(
            data["values"]
        )
    else:
        out["values"] = []
    return out
