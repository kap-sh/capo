"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#RecommendedActionFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.filter_values
    import capo_compute_optimizer_automation.types.recommended_action_filter_name


class RecommendedActionFilter(TypedDict, closed=True):
    name: "capo_compute_optimizer_automation.types.recommended_action_filter_name.RecommendedActionFilterName"
    """<p>The name of the filter field to apply.</p>"""
    values: "capo_compute_optimizer_automation.types.filter_values.FilterValues"
    """<p>The list of values to filter by for the specified filter name. Wildcards aren't supported. An asterisk (<code>*</code>) or a question mark (<code>?</code>) in a value matches only that literal character. How a value is matched depends on the filter name:</p> <dl> <dt>ResourceType, RecommendedActionType, ResourceId, and AccountId</dt> <dd> <p>The value that you specify must exactly match the corresponding field of the recommended action, including case. For example, specify <code>EbsVolume</code>, not <code>ebsvolume</code>.</p> </dd> <dt>CurrentResourceDetailsEbsVolumeType</dt> <dd> <p>Matches when the value appears anywhere in the current resource details of the recommended action, which include the volume type, size, IOPS, and throughput. Matching is case sensitive, and a partial value also matches. For example, <code>gp</code> matches both <code>gp2</code> and <code>gp3</code> volumes, and <code>100</code> matches any volume whose size, IOPS, or throughput contains 100. To filter by volume type, specify the complete volume type, such as <code>gp3</code> or <code>io2</code>.</p> </dd> <dt>ResourceTagsKey and ResourceTagsValue</dt> <dd> <p>Matches when the value appears anywhere in the tags of the resource. Both filter names search every tag key and tag value. Matching is case sensitive, and a partial value also matches. For example, a <code>ResourceTagsKey</code> value of <code>test</code> matches a resource that has a tag value of <code>test</code>.</p> </dd> <dt>LookBackPeriodInDays</dt> <dd> <p>Matches when the lookback period of the recommended action equals the value. Specify a number of days, such as <code>14</code>.</p> </dd> <dt>RestartNeeded</dt> <dd> <p>Matches recommended actions based on whether implementing them requires a resource restart. Specify <code>true</code> or <code>false</code>.</p> </dd> </dl>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: RecommendedActionFilter) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_compute_optimizer_automation.types.filter_values

    out["values"] = (
        capo_compute_optimizer_automation.types.filter_values.serialize_aws_json_1_0(
            value["values"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> RecommendedActionFilter:
    out: RecommendedActionFilter = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("values") is not None:
        import capo_compute_optimizer_automation.types.filter_values

        out["values"] = (
            capo_compute_optimizer_automation.types.filter_values.deserialize_aws_json_1_0(
                data["values"]
            )
        )
    else:
        out["values"] = []
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RecommendedActionFilter) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_compute_optimizer_automation.types.filter_values

    out["values"] = (
        capo_compute_optimizer_automation.types.filter_values.serialize_cbor(
            value["values"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> RecommendedActionFilter:
    out: RecommendedActionFilter = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("values") is not None:
        import capo_compute_optimizer_automation.types.filter_values

        out["values"] = (
            capo_compute_optimizer_automation.types.filter_values.deserialize_cbor(
                data["values"]
            )
        )
    else:
        out["values"] = []
    return out
