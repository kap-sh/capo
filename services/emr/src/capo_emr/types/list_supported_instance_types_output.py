"""Generated from Smithy shape ``com.amazonaws.emr#ListSupportedInstanceTypesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.string
    import capo_emr.types.supported_instance_types_list


class ListSupportedInstanceTypesOutput(TypedDict, closed=True):
    supported_instance_types: NotRequired[
        "capo_emr.types.supported_instance_types_list.SupportedInstanceTypesList"
    ]
    """<p>The list of instance types that the release specified in <code>ListSupportedInstanceTypesInput$ReleaseLabel</code> supports, filtered by Amazon Web Services Region.</p>"""
    marker: NotRequired["capo_emr.types.string.String"]
    """<p>The pagination token that marks the next set of results to retrieve.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListSupportedInstanceTypesOutput:
    out: ListSupportedInstanceTypesOutput = {}  # type: ignore[typeddict-item]
    if data.get("SupportedInstanceTypes") is not None:
        import capo_emr.types.supported_instance_types_list

        out["supported_instance_types"] = (
            capo_emr.types.supported_instance_types_list._deserialize_aws_json_1_1(
                data["SupportedInstanceTypes"]
            )
        )
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    return out
