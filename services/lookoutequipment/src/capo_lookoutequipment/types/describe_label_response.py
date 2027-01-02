"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#DescribeLabelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.comments
    import capo_lookoutequipment.types.equipment
    import capo_lookoutequipment.types.fault_code
    import capo_lookoutequipment.types.label_group_arn
    import capo_lookoutequipment.types.label_group_name
    import capo_lookoutequipment.types.label_id
    import capo_lookoutequipment.types.label_rating
    import capo_lookoutequipment.types.timestamp


class DescribeLabelResponse(TypedDict, closed=True):
    label_group_name: NotRequired[
        "capo_lookoutequipment.types.label_group_name.LabelGroupName"
    ]
    """<p> The name of the requested label group. </p>"""
    label_group_arn: NotRequired[
        "capo_lookoutequipment.types.label_group_arn.LabelGroupArn"
    ]
    """<p> The Amazon Resource Name (ARN) of the requested label group. </p>"""
    label_id: NotRequired["capo_lookoutequipment.types.label_id.LabelId"]
    """<p> The ID of the requested label. </p>"""
    start_time: NotRequired["capo_lookoutequipment.types.timestamp.Timestamp"]
    """<p> The start time of the requested label. </p>"""
    end_time: NotRequired["capo_lookoutequipment.types.timestamp.Timestamp"]
    """<p> The end time of the requested label. </p>"""
    rating: NotRequired["capo_lookoutequipment.types.label_rating.LabelRating"]
    """<p> Indicates whether a labeled event represents an anomaly. </p>"""
    fault_code: NotRequired["capo_lookoutequipment.types.fault_code.FaultCode"]
    """<p> Indicates the type of anomaly associated with the label. </p> <p>Data in this field will be retained for service usage. Follow best practices for the security of your data.</p>"""
    notes: NotRequired["capo_lookoutequipment.types.comments.Comments"]
    """<p>Metadata providing additional information about the label.</p> <p>Data in this field will be retained for service usage. Follow best practices for the security of your data.</p>"""
    equipment: NotRequired["capo_lookoutequipment.types.equipment.Equipment"]
    """<p> Indicates that a label pertains to a particular piece of equipment. </p>"""
    created_at: NotRequired["capo_lookoutequipment.types.timestamp.Timestamp"]
    """<p> The time at which the label was created. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeLabelResponse:
    out: DescribeLabelResponse = {}  # type: ignore[typeddict-item]
    if data.get("LabelGroupName") is not None:
        out["label_group_name"] = data["LabelGroupName"]
    if data.get("LabelGroupArn") is not None:
        out["label_group_arn"] = data["LabelGroupArn"]
    if data.get("LabelId") is not None:
        out["label_id"] = data["LabelId"]
    if data.get("StartTime") is not None:
        import capo_lookoutequipment.types.timestamp

        out["start_time"] = (
            capo_lookoutequipment.types.timestamp._deserialize_aws_json_1_0(
                data["StartTime"]
            )
        )
    if data.get("EndTime") is not None:
        import capo_lookoutequipment.types.timestamp

        out["end_time"] = (
            capo_lookoutequipment.types.timestamp._deserialize_aws_json_1_0(
                data["EndTime"]
            )
        )
    if data.get("Rating") is not None:
        import capo_lookoutequipment.types.label_rating

        out["rating"] = (
            capo_lookoutequipment.types.label_rating._deserialize_aws_json_1_0(
                data["Rating"]
            )
        )
    if data.get("FaultCode") is not None:
        out["fault_code"] = data["FaultCode"]
    if data.get("Notes") is not None:
        out["notes"] = data["Notes"]
    if data.get("Equipment") is not None:
        out["equipment"] = data["Equipment"]
    if data.get("CreatedAt") is not None:
        import capo_lookoutequipment.types.timestamp

        out["created_at"] = (
            capo_lookoutequipment.types.timestamp._deserialize_aws_json_1_0(
                data["CreatedAt"]
            )
        )
    return out
