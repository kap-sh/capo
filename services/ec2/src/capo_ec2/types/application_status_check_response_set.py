"""Generated from Smithy shape ``com.amazonaws.ec2#ApplicationStatusCheckResponseSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.application_status_check_response_object

ApplicationStatusCheckResponseSet: TypeAlias = list[
    "capo_ec2.types.application_status_check_response_object.ApplicationStatusCheckResponseObject"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ApplicationStatusCheckResponseSet:
    import capo_ec2.types.application_status_check_response_object

    out: ApplicationStatusCheckResponseSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.application_status_check_response_object._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> ApplicationStatusCheckResponseSet:
    import capo_ec2.types.application_status_check_response_object

    out: ApplicationStatusCheckResponseSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.application_status_check_response_object._deserialize_ec2_query(
                child
            )
        )
    return out
