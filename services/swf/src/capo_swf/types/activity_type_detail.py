"""Generated from Smithy shape ``com.amazonaws.swf#ActivityTypeDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_swf.errors import DeserializationError

if TYPE_CHECKING:
    import capo_swf.types.activity_type_configuration
    import capo_swf.types.activity_type_info


class ActivityTypeDetail(TypedDict, closed=True):
    type_info: "capo_swf.types.activity_type_info.ActivityTypeInfo"
    """<p>General information about the activity type.</p> <p>The status of activity type (returned in the ActivityTypeInfo structure) can be one of the following.</p> <ul> <li> <p> <code>REGISTERED</code> – The type is registered and available. Workers supporting this type should be running. </p> </li> <li> <p> <code>DEPRECATED</code> – The type was deprecated using <a>DeprecateActivityType</a>, but is still in use. You should keep workers supporting this type running. You cannot create new tasks of this type. </p> </li> </ul>"""
    configuration: (
        "capo_swf.types.activity_type_configuration.ActivityTypeConfiguration"
    )
    """<p>The configuration settings registered with the activity type.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ActivityTypeDetail:
    out: ActivityTypeDetail = {}  # type: ignore[typeddict-item]
    if data.get("typeInfo") is not None:
        import capo_swf.types.activity_type_info

        out["type_info"] = capo_swf.types.activity_type_info._deserialize_aws_json_1_0(
            data["typeInfo"]
        )
    else:
        raise DeserializationError("ActivityTypeDetail.type_info required")
    if data.get("configuration") is not None:
        import capo_swf.types.activity_type_configuration

        out["configuration"] = (
            capo_swf.types.activity_type_configuration._deserialize_aws_json_1_0(
                data["configuration"]
            )
        )
    else:
        raise DeserializationError("ActivityTypeDetail.configuration required")
    return out
