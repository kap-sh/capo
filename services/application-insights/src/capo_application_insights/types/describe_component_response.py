"""Generated from Smithy shape ``com.amazonaws.applicationinsights#DescribeComponentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_insights.types.application_component
    import capo_application_insights.types.resource_list


class DescribeComponentResponse(TypedDict, closed=True):
    application_component: NotRequired[
        "capo_application_insights.types.application_component.ApplicationComponent"
    ]
    resource_list: NotRequired[
        "capo_application_insights.types.resource_list.ResourceList"
    ]
    """<p>The list of resource ARNs that belong to the component.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeComponentResponse:
    out: DescribeComponentResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationComponent") is not None:
        import capo_application_insights.types.application_component

        out["application_component"] = (
            capo_application_insights.types.application_component._deserialize_aws_json_1_1(
                data["ApplicationComponent"]
            )
        )
    if data.get("ResourceList") is not None:
        import capo_application_insights.types.resource_list

        out["resource_list"] = (
            capo_application_insights.types.resource_list._deserialize_aws_json_1_1(
                data["ResourceList"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeComponentResponse:
    out: DescribeComponentResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationComponent") is not None:
        import capo_application_insights.types.application_component

        out["application_component"] = (
            capo_application_insights.types.application_component._deserialize_cbor(
                data["ApplicationComponent"]
            )
        )
    if data.get("ResourceList") is not None:
        import capo_application_insights.types.resource_list

        out["resource_list"] = (
            capo_application_insights.types.resource_list._deserialize_cbor(
                data["ResourceList"]
            )
        )
    return out
