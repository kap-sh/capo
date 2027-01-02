"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#LabelsInputConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.label_group_name
    import capo_lookoutequipment.types.labels_s3_input_configuration


class LabelsInputConfiguration(TypedDict, closed=True):
    s3_input_configuration: NotRequired[
        "capo_lookoutequipment.types.labels_s3_input_configuration.LabelsS3InputConfiguration"
    ]
    """<p>Contains location information for the S3 location being used for label data. </p>"""
    label_group_name: NotRequired[
        "capo_lookoutequipment.types.label_group_name.LabelGroupName"
    ]
    """<p> The name of the label group to be used for label data. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: LabelsInputConfiguration) -> dict:
    out: dict = {}
    if "s3_input_configuration" in value:
        import capo_lookoutequipment.types.labels_s3_input_configuration

        out["S3InputConfiguration"] = (
            capo_lookoutequipment.types.labels_s3_input_configuration._serialize_aws_json_1_0(
                value["s3_input_configuration"]
            )
        )
    if "label_group_name" in value:
        out["LabelGroupName"] = value["label_group_name"]
    return out


def _deserialize_aws_json_1_0(data: dict) -> LabelsInputConfiguration:
    out: LabelsInputConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("S3InputConfiguration") is not None:
        import capo_lookoutequipment.types.labels_s3_input_configuration

        out["s3_input_configuration"] = (
            capo_lookoutequipment.types.labels_s3_input_configuration._deserialize_aws_json_1_0(
                data["S3InputConfiguration"]
            )
        )
    if data.get("LabelGroupName") is not None:
        out["label_group_name"] = data["LabelGroupName"]
    return out
