"""Generated from Smithy shape ``com.amazonaws.glue#ApplyMapping``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.mappings
    import capo_glue.types.node_name
    import capo_glue.types.one_input


class ApplyMapping(TypedDict, closed=True):
    name: "capo_glue.types.node_name.NodeName"
    """<p>The name of the transform node.</p>"""
    inputs: "capo_glue.types.one_input.OneInput"
    """<p>The data inputs identified by their node names.</p>"""
    mapping: "capo_glue.types.mappings.Mappings"
    """<p>Specifies the mapping of data property keys in the data source to data property keys in the data target.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ApplyMapping) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    import capo_glue.types.one_input

    out["Inputs"] = capo_glue.types.one_input._serialize_aws_json_1_1(value["inputs"])
    import capo_glue.types.mappings

    out["Mapping"] = capo_glue.types.mappings._serialize_aws_json_1_1(value["mapping"])
    return out


def _deserialize_aws_json_1_1(data: dict) -> ApplyMapping:
    out: ApplyMapping = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Inputs") is not None:
        import capo_glue.types.one_input

        out["inputs"] = capo_glue.types.one_input._deserialize_aws_json_1_1(
            data["Inputs"]
        )
    else:
        out["inputs"] = []
    if data.get("Mapping") is not None:
        import capo_glue.types.mappings

        out["mapping"] = capo_glue.types.mappings._deserialize_aws_json_1_1(
            data["Mapping"]
        )
    else:
        out["mapping"] = []
    return out
